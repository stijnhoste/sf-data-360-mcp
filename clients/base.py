"""
Base client class with common HTTP request handling for Data Cloud Connect API.
"""
import json
import logging
import os
from typing import Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)

# Configurable API version (default: v65.0)
API_VERSION = os.getenv('DC_API_VERSION', 'v65.0')

# Retry configuration (configurable via environment)
RETRY_TOTAL = int(os.getenv('DC_RETRY_TOTAL', '3'))
RETRY_BACKOFF = float(os.getenv('DC_RETRY_BACKOFF', '0.5'))

# Rate limiting configuration (configurable via environment)
# Default: 100 requests per 20 seconds (Salesforce typical limit)
RATE_LIMIT_REQUESTS = int(os.getenv('DC_RATE_LIMIT_REQUESTS', '100'))
RATE_LIMIT_WINDOW = int(os.getenv('DC_RATE_LIMIT_WINDOW', '20'))


class RateLimiter:
    """Simple sliding window rate limiter to prevent API throttling."""

    def __init__(self, max_requests: int = RATE_LIMIT_REQUESTS, window_seconds: int = RATE_LIMIT_WINDOW):
        self.max_requests = max_requests
        self.window = window_seconds
        self._requests: list[float] = []

    def wait_if_needed(self):
        """Block if we're at the rate limit, waiting until a slot opens."""
        import time
        now = time.time()

        # Remove requests outside the window
        self._requests = [t for t in self._requests if t > now - self.window]

        if len(self._requests) >= self.max_requests:
            # Wait until the oldest request falls outside the window
            sleep_time = self._requests[0] + self.window - now + 0.1
            if sleep_time > 0:
                logger.debug(f"Rate limit reached, waiting {sleep_time:.2f}s")
                time.sleep(sleep_time)
                # Clean up again after sleeping
                now = time.time()
                self._requests = [t for t in self._requests if t > now - self.window]

        self._requests.append(time.time())


# Global rate limiter instance (shared across all clients)
_rate_limiter = RateLimiter()


def create_retry_session() -> requests.Session:
    """Create a requests session with retry logic for transient failures."""
    session = requests.Session()

    retry_strategy = Retry(
        total=RETRY_TOTAL,
        backoff_factor=RETRY_BACKOFF,
        status_forcelist=[500, 502, 503, 504],  # Retry on server errors
        allowed_methods=["GET", "POST", "PATCH", "PUT", "DELETE"],
        raise_on_status=False,  # Don't raise, let us handle errors
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


class DataCloudAPIError(Exception):
    """Custom exception for Data Cloud API errors with structured information."""

    def __init__(self, status_code: int, reason: str, message: str):
        self.status_code = status_code
        self.reason = reason
        self.message = message
        super().__init__(f"[{status_code}] {reason}: {message}")


class BaseClient:
    """
    Base client for Salesforce Data Cloud Connect API.

    Provides common HTTP request handling for all domain-specific clients.
    Uses duck-typing for the session object - expects any object with
    get_token() and get_instance_url() methods.
    """

    def __init__(self, oauth_session):
        """
        Initialize the client with an OAuth session.

        Args:
            oauth_session: Any object with get_token() and get_instance_url() methods.
                          Works with both OAuthSession (original) and SFCLISession (this fork).
        """
        self.oauth_session = oauth_session
        self._session = create_retry_session()

    def _get_base_url(self) -> str:
        """Get the base URL for Connect API endpoints."""
        instance_url = self.oauth_session.get_instance_url()
        return f"{instance_url}/services/data/{API_VERSION}/ssot"

    def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[dict] = None,
        json_body: Optional[dict] = None,
        timeout: int = 120,
    ) -> dict:
        """
        Make an HTTP request to the Connect API.

        Args:
            method: HTTP method (GET, POST, PATCH, PUT, DELETE)
            endpoint: API endpoint path (without base URL)
            params: Query parameters
            json_body: JSON body for POST/PATCH/PUT requests
            timeout: Request timeout in seconds

        Returns:
            dict: Parsed JSON response or error dict

        Raises:
            DataCloudAPIError: On API errors (4xx, 5xx responses)
        """
        # Strip leading slash from endpoint to avoid double-slash in URL
        endpoint = endpoint.lstrip('/')
        url = f"{self._get_base_url()}/{endpoint}"
        headers = {
            "Authorization": f"Bearer {self.oauth_session.get_token()}",
            "Content-Type": "application/json",
        }

        logger.debug(f"API Request: {method} {url}")
        if params:
            logger.debug(f"Params: {params}")
        if json_body:
            logger.debug(f"Body: {json.dumps(json_body)[:500]}...")

        # Apply rate limiting before making request
        _rate_limiter.wait_if_needed()

        try:
            response = self._session.request(
                method=method,
                url=url,
                headers=headers,
                params=params,
                json=json_body,
                timeout=timeout,
            )

            logger.debug(f"Response: {response.status_code} ({response.elapsed.total_seconds():.2f}s)")

            # Handle errors
            if response.status_code >= 400:
                error_message = self._parse_error_response(response)
                raise DataCloudAPIError(
                    status_code=response.status_code,
                    reason=response.reason,
                    message=error_message,
                )

            # Handle empty responses (DELETE, etc.)
            if response.status_code == 204 or not response.text:
                return {"success": True}

            return response.json()

        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise DataCloudAPIError(
                status_code=0,
                reason="RequestError",
                message=str(e),
            )

    def _parse_error_response(self, response: requests.Response) -> str:
        """Parse error message from API response."""
        try:
            payload = response.json()
            # Connect API error format: list with first element containing JSON string in "message"
            if isinstance(payload, list) and len(payload) > 0:
                structured_message = payload[0]
                try:
                    errors_details_json = structured_message.get("message", "")
                    details = json.loads(errors_details_json) if errors_details_json else None
                    if details:
                        return errors_details_json
                except json.JSONDecodeError:
                    return structured_message.get("message", response.text)
            elif isinstance(payload, dict):
                # Single error object
                return payload.get("message", payload.get("error", response.text))
        except json.JSONDecodeError:
            pass
        return response.text
