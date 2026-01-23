"""Tests for SQL query client."""

import pytest
from unittest.mock import Mock, patch, MagicMock
import requests

from clients.sql import run_query
from clients.base import DataCloudAPIError, API_VERSION


class TestRunQuery:
    """Tests for run_query function."""

    @pytest.fixture
    def mock_session(self, mock_oauth_session):
        """Return mock OAuth session."""
        return mock_oauth_session

    def test_simple_query_success(self, mock_session):
        """Test successful simple query execution."""
        # Mock submit response
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [[1, "Test"]],
            "metadata": [{"name": "id"}, {"name": "name"}],
            "status": {
                "queryId": "query-123",
                "completionStatus": "Finished",
                "rowCount": 1
            }
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.5

        with patch('clients.sql.requests.post', return_value=submit_response):
            result = run_query(mock_session, 'SELECT id, name FROM test')

        assert "data" in result
        assert "metadata" in result
        assert result["data"] == [[1, "Test"]]

    def test_query_with_dataspace(self, mock_session):
        """Test query with custom dataspace."""
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [],
            "metadata": [],
            "status": {"queryId": "q1", "completionStatus": "Finished", "rowCount": 0}
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response) as mock_post:
            run_query(mock_session, 'SELECT 1', dataspace='custom_space')

        call_kwargs = mock_post.call_args[1]
        assert call_kwargs['params']['dataspace'] == 'custom_space'

    def test_query_url_uses_api_version(self, mock_session):
        """Test that query URL includes correct API version."""
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [],
            "metadata": [],
            "status": {"queryId": "q1", "completionStatus": "Finished", "rowCount": 0}
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response) as mock_post:
            run_query(mock_session, 'SELECT 1')

        call_url = mock_post.call_args[0][0]
        assert API_VERSION in call_url
        assert '/ssot/query-sql' in call_url

    def test_query_error_response(self, mock_session):
        """Test query with error response."""
        error_response = Mock()
        error_response.status_code = 400
        error_response.reason = "Bad Request"
        error_response.text = '{"errorCode": "INVALID_SQL", "message": "Syntax error"}'
        error_response.json.return_value = [{"message": "Syntax error"}]
        error_response.elapsed = Mock()
        error_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=error_response):
            with pytest.raises(DataCloudAPIError) as exc_info:
                run_query(mock_session, 'INVALID SQL')

        assert exc_info.value.status_code == 400

    def test_query_with_long_polling(self, mock_session):
        """Test query that requires long-polling."""
        # First response: not finished (needs polling)
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [],
            "metadata": [{"name": "count"}],
            "status": {
                "queryId": "q-poll",
                "completionStatus": "Running",
                "rowCount": 0
            }
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        # Poll response: finished
        poll_response = Mock()
        poll_response.status_code = 200
        poll_response.json.return_value = {
            "completionStatus": "Finished",
            "rowCount": 1
        }
        poll_response.elapsed = Mock()
        poll_response.elapsed.total_seconds.return_value = 0.1

        # Rows response
        rows_response = Mock()
        rows_response.status_code = 200
        rows_response.json.return_value = {
            "data": [[1]],
            "returnedRows": 1
        }
        rows_response.elapsed = Mock()
        rows_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response):
            with patch('clients.sql.requests.get', side_effect=[poll_response, rows_response]):
                result = run_query(mock_session, 'SELECT COUNT(*) FROM big_table')

        assert result["data"] == [[1]]

    def test_query_timeout(self, mock_session):
        """Test query timeout raises Timeout exception."""
        from requests.exceptions import Timeout
        with patch('clients.sql.requests.post', side_effect=Timeout("timeout")):
            with pytest.raises(Timeout):
                run_query(mock_session, 'SELECT 1')

    def test_query_connection_error(self, mock_session):
        """Test query connection error raises ConnectionError exception."""
        from requests.exceptions import ConnectionError
        with patch('clients.sql.requests.post', side_effect=ConnectionError("failed")):
            with pytest.raises(ConnectionError):
                run_query(mock_session, 'SELECT 1')

    def test_query_pagination(self, mock_session):
        """Test query with pagination (row fetching)."""
        # Submit response: query finished with 4 rows, but only 2 returned initially
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [[1], [2]],
            "metadata": [{"name": "id"}],
            "status": {
                "queryId": "q-page",
                "completionStatus": "Finished",
                "rowCount": 4  # Total rows is 4
            }
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        # Rows fetch response (remaining rows)
        rows_response = Mock()
        rows_response.status_code = 200
        rows_response.json.return_value = {
            "data": [[3], [4]],
            "returnedRows": 2
        }
        rows_response.elapsed = Mock()
        rows_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response):
            with patch('clients.sql.requests.get', return_value=rows_response):
                result = run_query(mock_session, 'SELECT id FROM many_rows')

        # Should have aggregated all rows
        assert len(result["data"]) == 4

    def test_query_empty_result(self, mock_session):
        """Test query with empty result."""
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [],
            "metadata": [{"name": "id"}],
            "status": {
                "queryId": "q-empty",
                "completionStatus": "Finished",
                "rowCount": 0
            }
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response):
            result = run_query(mock_session, 'SELECT id FROM empty_table')

        assert result["data"] == []

    def test_query_workload_name(self, mock_session):
        """Test query with custom workload name."""
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [],
            "metadata": [],
            "status": {"queryId": "q1", "completionStatus": "Finished", "rowCount": 0}
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response) as mock_post:
            run_query(mock_session, 'SELECT 1', workload_name='custom-workload')

        call_kwargs = mock_post.call_args[1]
        assert call_kwargs['params']['workloadName'] == 'custom-workload'

    def test_query_without_workload_name(self, mock_session):
        """Test query without workload name."""
        submit_response = Mock()
        submit_response.status_code = 201
        submit_response.json.return_value = {
            "data": [],
            "metadata": [],
            "status": {"queryId": "q1", "completionStatus": "Finished", "rowCount": 0}
        }
        submit_response.elapsed = Mock()
        submit_response.elapsed.total_seconds.return_value = 0.1

        with patch('clients.sql.requests.post', return_value=submit_response) as mock_post:
            run_query(mock_session, 'SELECT 1', workload_name=None)

        call_kwargs = mock_post.call_args[1]
        assert 'workloadName' not in call_kwargs['params']
