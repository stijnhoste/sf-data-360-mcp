"""Connections API mixin for ConnectAPIClient."""

from typing import Optional


class ConnectionsMixin:
    """Mixin providing connection and connector management methods."""

    # ============================================================
    # Connections (core)
    # ============================================================

    def list_connections(self, connector_type: str | None = None, **filters) -> dict:
        """
        List connections.

        The Connect API spec requires `connectorType`, but this method keeps it optional for
        backwards compatibility. Any additional keyword args are passed through as query params.
        """
        params: dict = {}
        if connector_type:
            params["connectorType"] = connector_type
        params.update({k: v for k, v in (filters or {}).items() if v is not None})
        return self._request("GET", "/connections", params=params or None)

    def get_connection(self, connection_id: str) -> dict:
        """Get details for a specific connection."""
        return self._request("GET", f"/connections/{connection_id}")

    def create_connection(self, connection_definition: dict) -> dict:
        """Create a new connection."""
        return self._request("POST", "/connections", json_data=connection_definition)

    def update_connection(self, connection_id: str, updates: dict) -> dict:
        """Partially update a connection (PATCH)."""
        return self._request("PATCH", f"/connections/{connection_id}", json_data=updates)

    def replace_connection(self, connection_id: str, connection_definition: dict) -> dict:
        """Replace a connection (PUT)."""
        return self._request("PUT", f"/connections/{connection_id}", json_data=connection_definition)

    def delete_connection(self, connection_id: str) -> dict:
        """Delete a connection."""
        return self._request("DELETE", f"/connections/{connection_id}")

    # ============================================================
    # Connectors
    # ============================================================

    def list_connectors(self) -> dict:
        """List all available connector types."""
        return self._request("GET", "/connectors")

    def get_connector(self, connector_type: str) -> dict:
        """Get details for a specific connector type."""
        return self._request("GET", f"/connectors/{connector_type}")

    # ============================================================
    # Connection schema / endpoints / sitemap
    # ============================================================

    def get_connection_schema(self, connection_id: str) -> dict:
        """Get the schema model for a connection."""
        return self._request("GET", f"/connections/{connection_id}/schema")

    def upsert_connection_schema(self, connection_id: str, schema_definition: dict) -> dict:
        """Create or update the schema model for a connection."""
        return self._request("PUT", f"/connections/{connection_id}/schema", json_data=schema_definition)

    def test_connection_schema(self, connection_id: str, payload: Optional[dict] = None) -> dict:
        """Test the schema model for a connection."""
        return self._request(
            "POST",
            f"/connections/{connection_id}/schema/actions/test",
            json_data=payload or {},
        )

    def get_connection_endpoints(self, connection_id: str) -> dict:
        """Get available endpoints for a connection."""
        return self._request("GET", f"/connections/{connection_id}/endpoints")

    def get_connection_sitemap(self, connection_id: str) -> dict:
        """Get the sitemap for a Streaming App connection."""
        return self._request("GET", f"/connections/{connection_id}/sitemap")

    def upsert_connection_sitemap(self, connection_id: str, sitemap_definition: dict) -> dict:
        """Create or update the sitemap for a Streaming App connection."""
        return self._request("PUT", f"/connections/{connection_id}/sitemap", json_data=sitemap_definition)

    # ============================================================
    # Connection objects / preview / fields
    # ============================================================

    def get_connection_objects(self, connection_id: str, payload: Optional[dict] = None) -> dict:
        """Get available objects for a connection."""
        return self._request("POST", f"/connections/{connection_id}/objects", json_data=payload or {})

    def get_connection_object_fields(
        self,
        connection_id: str,
        resource_name: str,
        payload: Optional[dict] = None,
    ) -> dict:
        """Get fields for an object in a connection."""
        return self._request(
            "POST",
            f"/connections/{connection_id}/objects/{resource_name}/fields",
            json_data=payload or {},
        )

    def preview_connection_object(
        self,
        connection_id: str,
        resource_name: str,
        payload: Optional[dict] = None,
    ) -> dict:
        """Preview data from an object in a connection."""
        return self._request(
            "POST",
            f"/connections/{connection_id}/objects/{resource_name}/preview",
            json_data=payload or {},
        )

    # ============================================================
    # Connection databases
    # ============================================================

    def get_connection_databases(self, connection_id: str, payload: Optional[dict] = None) -> dict:
        """List databases available from this connection."""
        return self._request("POST", f"/connections/{connection_id}/databases", json_data=payload or {})

    def get_connection_database_schemas(self, connection_id: str, payload: Optional[dict] = None) -> dict:
        """List database schemas available from this connection."""
        return self._request("POST", f"/connections/{connection_id}/database-schemas", json_data=payload or {})

    # ============================================================
    # Connection actions
    # ============================================================

    def test_connections(self, payload: Optional[dict] = None) -> dict:
        """Test connections (bulk / generic)."""
        return self._request("POST", "/connections/actions/test", json_data=payload or {})

    def run_connections_action(self, action_name: str, payload: Optional[dict] = None) -> dict:
        """Run a named connection action (bulk / generic)."""
        return self._request("POST", f"/connections/actions/{action_name}", json_data=payload or {})

    def run_connection_action(self, connection_id: str, action_name: str, payload: Optional[dict] = None) -> dict:
        """Run a named action for a specific connection."""
        return self._request("POST", f"/connections/{connection_id}/actions/{action_name}", json_data=payload or {})

    def test_connection(self, connection_id: str, payload: Optional[dict] = None) -> dict:
        """Test a specific connection."""
        return self._request("POST", f"/connections/{connection_id}/actions/test", json_data=payload or {})
