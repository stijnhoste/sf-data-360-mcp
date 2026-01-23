"""Pytest fixtures for mocking Salesforce API interactions."""

import pytest
from unittest.mock import Mock, MagicMock


@pytest.fixture
def mock_oauth_session():
    """Create a mock OAuth session with required methods."""
    session = Mock()
    session.get_token.return_value = "mock_access_token_12345"
    session.get_instance_url.return_value = "https://test.my.salesforce.com"
    return session


@pytest.fixture
def mock_response():
    """Factory fixture for creating mock responses."""
    def _create_response(status_code=200, json_data=None, text=None, reason="OK"):
        response = Mock()
        response.status_code = status_code
        response.reason = reason
        # Default to non-empty text so _request returns json(), not {"success": True}
        response.text = text if text is not None else "{}"
        response.json.return_value = json_data or {}
        response.elapsed = Mock()
        response.elapsed.total_seconds.return_value = 0.5
        return response
    return _create_response


@pytest.fixture
def mock_session_with_response(mock_oauth_session, mock_response):
    """Create a mock session that returns a specific response."""
    def _create(status_code=200, json_data=None):
        from clients.base import create_retry_session
        from unittest.mock import patch

        response = mock_response(status_code, json_data)

        with patch.object(create_retry_session(), 'request', return_value=response):
            from clients import ConnectAPIClient
            return ConnectAPIClient(mock_oauth_session)

    return _create


@pytest.fixture
def sample_segment():
    """Sample segment data for testing."""
    return {
        "apiName": "Test_Segment",
        "displayName": "Test Segment",
        "segmentStatus": "ACTIVE",
        "lastSegmentMemberCount": 100,
        "publishStatus": "SUCCESS"
    }


@pytest.fixture
def sample_segments_response(sample_segment):
    """Sample list_segments response."""
    return {
        "segments": [sample_segment],
        "totalSize": 1
    }


@pytest.fixture
def sample_tables_response():
    """Sample list_tables response."""
    return {
        "data": [
            ["ssot__Individual__dlm"],
            ["ssot__Account__dlm"],
            ["ssot__SalesOrder__dlm"]
        ],
        "metadata": [{"name": "TABLE_NAME"}]
    }


@pytest.fixture
def sample_error_response():
    """Sample API error response."""
    return [
        {
            "errorCode": "NOT_FOUND",
            "message": '{"errorCode": "NOT_FOUND", "message": "Segment not found"}'
        }
    ]
