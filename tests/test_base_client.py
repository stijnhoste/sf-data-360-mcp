"""Tests for BaseClient with retry and rate limiting."""

import pytest
from unittest.mock import Mock, patch, MagicMock
import requests

from clients.base import (
    BaseClient,
    DataCloudAPIError,
    RateLimiter,
    create_retry_session,
    API_VERSION,
    RETRY_TOTAL,
    RATE_LIMIT_REQUESTS,
)


class TestBaseClient:
    """Tests for BaseClient initialization and configuration."""

    def test_init_creates_session(self, mock_oauth_session):
        """Test that BaseClient creates a retry session on init."""
        client = BaseClient(mock_oauth_session)
        assert client.oauth_session == mock_oauth_session
        assert client._session is not None

    def test_get_base_url(self, mock_oauth_session):
        """Test base URL construction."""
        client = BaseClient(mock_oauth_session)
        url = client._get_base_url()
        assert url == f"https://test.my.salesforce.com/services/data/{API_VERSION}/ssot"

    def test_request_success(self, mock_oauth_session, mock_response):
        """Test successful API request."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(200, {"success": True})

        with patch.object(client._session, 'request', return_value=response):
            result = client._request('GET', '/test-endpoint')

        assert result == {"success": True}

    def test_request_with_params(self, mock_oauth_session, mock_response):
        """Test request with query parameters."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(200, {"data": []})

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            client._request('GET', '/segments', params={'limit': 10})

        mock_req.assert_called_once()
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['params'] == {'limit': 10}

    def test_request_with_json_body(self, mock_oauth_session, mock_response):
        """Test request with JSON body."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(201, {"id": "123"})

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            client._request('POST', '/segments', json_body={'name': 'Test'})

        mock_req.assert_called_once()
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['json'] == {'name': 'Test'}

    def test_request_strips_leading_slash(self, mock_oauth_session, mock_response):
        """Test that leading slashes are stripped from endpoints."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(200, {})

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            client._request('GET', '/segments')
            client._request('GET', 'segments')

        # Both should result in the same URL
        calls = mock_req.call_args_list
        assert calls[0][1]['url'] == calls[1][1]['url']

    def test_request_404_raises_error(self, mock_oauth_session, mock_response):
        """Test that 404 response raises DataCloudAPIError."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(404, None, "Not Found", "Not Found")

        with patch.object(client._session, 'request', return_value=response):
            with pytest.raises(DataCloudAPIError) as exc_info:
                client._request('GET', '/segments/nonexistent')

        assert exc_info.value.status_code == 404

    def test_request_500_raises_error(self, mock_oauth_session, mock_response):
        """Test that 500 response raises DataCloudAPIError."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(500, None, "Internal Server Error", "Internal Server Error")

        with patch.object(client._session, 'request', return_value=response):
            with pytest.raises(DataCloudAPIError) as exc_info:
                client._request('GET', '/segments')

        assert exc_info.value.status_code == 500

    def test_request_timeout_raises_error(self, mock_oauth_session):
        """Test that timeout raises DataCloudAPIError."""
        client = BaseClient(mock_oauth_session)

        with patch.object(client._session, 'request', side_effect=requests.Timeout("timeout")):
            with pytest.raises(DataCloudAPIError) as exc_info:
                client._request('GET', '/segments')

        assert exc_info.value.status_code == 0
        assert "timeout" in exc_info.value.message.lower()

    def test_request_connection_error_raises_error(self, mock_oauth_session):
        """Test that connection error raises DataCloudAPIError."""
        client = BaseClient(mock_oauth_session)

        with patch.object(client._session, 'request', side_effect=requests.ConnectionError("failed")):
            with pytest.raises(DataCloudAPIError) as exc_info:
                client._request('GET', '/segments')

        assert exc_info.value.status_code == 0

    def test_request_204_returns_success(self, mock_oauth_session, mock_response):
        """Test that 204 No Content returns success dict."""
        client = BaseClient(mock_oauth_session)
        response = mock_response(204, None, "")

        with patch.object(client._session, 'request', return_value=response):
            result = client._request('DELETE', '/segments/test')

        assert result == {"success": True}


class TestDataCloudAPIError:
    """Tests for DataCloudAPIError exception."""

    def test_error_attributes(self):
        """Test error has correct attributes."""
        error = DataCloudAPIError(404, "Not Found", "Segment not found")
        assert error.status_code == 404
        assert error.reason == "Not Found"
        assert error.message == "Segment not found"

    def test_error_string_format(self):
        """Test error string representation."""
        error = DataCloudAPIError(500, "Internal Error", "Something broke")
        assert "[500]" in str(error)
        assert "Internal Error" in str(error)
        assert "Something broke" in str(error)


class TestRateLimiter:
    """Tests for RateLimiter."""

    def test_init_defaults(self):
        """Test rate limiter initializes with defaults."""
        limiter = RateLimiter()
        assert limiter.max_requests == RATE_LIMIT_REQUESTS
        assert limiter.window == 20

    def test_init_custom_values(self):
        """Test rate limiter with custom values."""
        limiter = RateLimiter(max_requests=10, window_seconds=5)
        assert limiter.max_requests == 10
        assert limiter.window == 5

    def test_allows_requests_under_limit(self):
        """Test that requests under limit are allowed immediately."""
        import time
        limiter = RateLimiter(max_requests=5, window_seconds=10)

        start = time.time()
        for _ in range(3):
            limiter.wait_if_needed()
        elapsed = time.time() - start

        # Should be nearly instant (under 0.1s)
        assert elapsed < 0.1

    def test_blocks_at_limit(self):
        """Test that requests at limit cause blocking."""
        import time
        limiter = RateLimiter(max_requests=3, window_seconds=1)

        start = time.time()
        for _ in range(5):
            limiter.wait_if_needed()
        elapsed = time.time() - start

        # Should have waited approximately 1 second
        assert elapsed >= 0.9

    def test_cleans_old_requests(self):
        """Test that old requests are removed from window."""
        import time
        limiter = RateLimiter(max_requests=2, window_seconds=0.5)

        # Make 2 requests (at limit)
        limiter.wait_if_needed()
        limiter.wait_if_needed()

        # Wait for window to expire
        time.sleep(0.6)

        # Should be able to make more requests without waiting
        start = time.time()
        limiter.wait_if_needed()
        elapsed = time.time() - start

        assert elapsed < 0.1


class TestRetrySession:
    """Tests for retry session creation."""

    def test_creates_session(self):
        """Test that create_retry_session returns a session."""
        session = create_retry_session()
        assert isinstance(session, requests.Session)

    def test_session_has_adapters(self):
        """Test that session has HTTP adapters mounted."""
        session = create_retry_session()
        assert 'https://' in session.adapters
        assert 'http://' in session.adapters


class TestAPIVersion:
    """Tests for API version configuration."""

    def test_default_api_version(self):
        """Test default API version is v65.0."""
        # This tests the current value; may need update if default changes
        assert API_VERSION == "v65.0"

    def test_api_version_in_url(self, mock_oauth_session):
        """Test API version appears in base URL."""
        client = BaseClient(mock_oauth_session)
        url = client._get_base_url()
        assert API_VERSION in url
