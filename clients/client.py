"""
Connect API Client for Salesforce Data Cloud.

This module provides the main ConnectAPIClient class with methods for all
Data Cloud Connect API endpoints: segments, activations, data streams,
transforms, connections, DLOs, DMOs, and more.

Connect APIs use standard OAuth tokens (no second token exchange like Direct APIs).
"""

import logging
from typing import Optional

from .base import BaseClient
from .mixins import (
    SegmentsMixin,
    ActivationsMixin,
    StreamsMixin,
    TransformsMixin,
    ConnectionsMixin,
    DLODMOMixin,
    DataSpacesMixin,
    MLMixin,
    InsightsMixin,
    IdentityMixin,
    GraphsMixin,
    ProfilesMixin,
    AdminMixin,
    CleanRoomMixin,
)

logger = logging.getLogger(__name__)


class ConnectAPIClient(
    BaseClient,
    SegmentsMixin,
    ActivationsMixin,
    StreamsMixin,
    TransformsMixin,
    ConnectionsMixin,
    DLODMOMixin,
    DataSpacesMixin,
    MLMixin,
    InsightsMixin,
    IdentityMixin,
    GraphsMixin,
    ProfilesMixin,
    AdminMixin,
    CleanRoomMixin,
):
    """
    Client for Data Cloud Connect APIs.

    Provides methods for all /services/data/v65.0/ssot/* endpoints including:
    - Segments and activations
    - Data streams and transforms
    - Connections and connectors
    - Data Lake Objects (DLOs) and Data Model Objects (DMOs)
    - Data spaces
    - Calculated insights and data graphs
    - Identity resolution
    - ML models and predictions
    - Document AI and semantic search
    - Admin and monitoring

    Methods are organized into domain-specific mixins for maintainability.
    See clients/mixins/ for implementation details.
    """

    def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[dict] = None,
        json_data: Optional[dict] = None
    ) -> dict:
        """
        Make an authenticated request to the Connect API.

        Wraps the base _request method to support json_data parameter name
        for backwards compatibility.
        """
        return super()._request(method, endpoint, params, json_body=json_data)

    # ========== Query API ==========
    # These methods stay in the main class as they're foundational

    def query_v1(self, query_definition: dict, params: Optional[dict] = None) -> dict:
        """Execute a query using the V1 query endpoint."""
        return self._request('POST', '/query', params=params or None, json_data=query_definition)

    def create_sql_query(
        self,
        sql: str,
        dataspace: str | None = None,
        workload_name: str | None = None,
        sql_parameters: Optional[dict] = None,
    ) -> dict:
        """Submit a SQL query for execution and get the first chunk of results."""
        params: dict = {}
        if dataspace:
            params["dataspace"] = dataspace
        if workload_name:
            params["workloadName"] = workload_name

        body: dict = {"sql": sql}
        if sql_parameters:
            body["sqlParameters"] = sql_parameters
        return self._request('POST', '/query-sql', params=params or None, json_data=body)

    def get_sql_query(
        self,
        query_id: str,
        dataspace: str | None = None,
        wait_time_ms: int | None = None,
        workload_name: str | None = None,
    ) -> dict:
        """Get the status of an SQL query request."""
        params: dict = {}
        if dataspace:
            params["dataspace"] = dataspace
        if wait_time_ms is not None:
            params["waitTimeMs"] = wait_time_ms
        if workload_name:
            params["workloadName"] = workload_name
        return self._request('GET', f'/query-sql/{query_id}', params=params or None)

    def get_sql_query_rows(
        self,
        query_id: str,
        dataspace: str | None = None,
        row_limit: int | None = None,
        offset: int | None = None,
        omit_schema: bool | None = None,
        workload_name: str | None = None,
    ) -> dict:
        """Get additional SQL query results that were not returned in the initial response."""
        params: dict = {}
        if dataspace:
            params["dataspace"] = dataspace
        if row_limit is not None:
            params["rowLimit"] = row_limit
        if offset is not None:
            params["offset"] = offset
        if omit_schema is not None:
            params["omitSchema"] = str(omit_schema).lower()
        if workload_name:
            params["workloadName"] = workload_name
        return self._request('GET', f'/query-sql/{query_id}/rows', params=params or None)

    def cancel_sql_query(self, query_id: str, dataspace: str | None = None, workload_name: str | None = None) -> dict:
        """Cancel a running SQL query."""
        params: dict = {}
        if dataspace:
            params["dataspace"] = dataspace
        if workload_name:
            params["workloadName"] = workload_name
        return self._request('DELETE', f'/query-sql/{query_id}', params=params or None)

    def query_v2(self, query_definition: dict) -> dict:
        """Execute a query using the V2 API."""
        return self._request('POST', '/queryv2', json_data=query_definition)

    def get_query_batch_v2(self, batch_id: str) -> dict:
        """Get the next batch of results from a V2 query."""
        return self._request('GET', f'/queryv2/{batch_id}')
