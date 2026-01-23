"""
Connection tools - manage data source connections.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param, resolve_field_default


@mcp.tool(description="List all connections")
def list_connections(
    connector_type: str = Field(description="Connector type (required). Use list_connectors() to see available types."),
) -> dict:
    """List all data source connections of a specific type."""
    ensure_session()
    resolved_type = resolve_field_default(connector_type)
    if not resolved_type or not isinstance(resolved_type, str):
        return {"error": "connector_type is required. Use list_connectors() to see available types."}
    return get_connect_api().list_connections(connector_type=resolved_type)


@mcp.tool(description="Get details for a specific connection")
def get_connection(
    connection_id: str = Field(description="ID of the connection"),
) -> dict:
    """Get connection configuration and status."""
    ensure_session()
    return get_connect_api().get_connection(connection_id)


@mcp.tool(description="Update a connection")
def update_connection(
    connection_id: str = Field(description="ID of the connection"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update connection configuration."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_connection(connection_id, update_data)


@mcp.tool(description="Delete a connection")
def delete_connection(
    connection_id: str = Field(description="ID of the connection to delete"),
) -> dict:
    """Delete a connection permanently."""
    ensure_session()
    return get_connect_api().delete_connection(connection_id)


@mcp.tool(description="Get available objects from a connection")
def get_connection_objects(
    connection_id: str = Field(description="ID of the connection"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """List objects available from this connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().get_connection_objects(connection_id, payload=payload)


@mcp.tool(description="Get schema for a connection")
def get_connection_schema(
    connection_id: str = Field(description="ID of the connection"),
) -> dict:
    """Get the schema information for a connection."""
    ensure_session()
    return get_connect_api().get_connection_schema(connection_id)


@mcp.tool(description="Get endpoints for a connection")
def get_connection_endpoints(
    connection_id: str = Field(description="ID of the connection"),
) -> dict:
    """Get available endpoints for a connection."""
    ensure_session()
    return get_connect_api().get_connection_endpoints(connection_id)


@mcp.tool(description="Get databases for a connection")
def get_connection_databases(
    connection_id: str = Field(description="ID of the connection"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """List databases available from this connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().get_connection_databases(connection_id, payload=payload)


@mcp.tool(description="Get database schemas for a connection")
def get_connection_database_schemas(
    connection_id: str = Field(description="ID of the connection"),
    database: Optional[str] = Field(default=None, description="Database name to filter by"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request (overrides database)"),
) -> dict:
    """List schemas in a database from this connection."""
    ensure_session()
    database = resolve_field_default(database)
    request_body = resolve_field_default(request_body)
    if request_body:
        payload = parse_json_param(request_body, "request_body")
    elif database:
        payload = {"database": database}
    else:
        payload = None
    return get_connect_api().get_connection_database_schemas(connection_id, payload=payload)


# ============================================================
# Connectors
# ============================================================

@mcp.tool(description="List available connector types")
def list_connectors() -> dict:
    """List all available connector types that can be used to create connections."""
    ensure_session()
    return get_connect_api().list_connectors()


@mcp.tool(description="Get details for a specific connector type")
def get_connector(
    connector_type: str = Field(description="The connector type"),
) -> dict:
    """Get configuration schema and details for a connector type."""
    ensure_session()
    return get_connect_api().get_connector(connector_type)


# ============================================================
# Connection Schema / Sitemap / Endpoints
# ============================================================

@mcp.tool(description="Upsert schema for a connection (PUT)")
def upsert_connection_schema(
    connection_id: str = Field(description="ID of the connection"),
    schema_definition: str = Field(description="JSON schema model definition"),
) -> dict:
    """Create or update a schema model for a connection."""
    ensure_session()
    payload = parse_json_param(schema_definition, "schema_definition")
    return get_connect_api().upsert_connection_schema(connection_id, payload)


@mcp.tool(description="Test schema for a connection")
def test_connection_schema(
    connection_id: str = Field(description="ID of the connection"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Test a schema model for a connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().test_connection_schema(connection_id, payload=payload)


@mcp.tool(description="Get sitemap for a connection")
def get_connection_sitemap(
    connection_id: str = Field(description="ID of the connection"),
) -> dict:
    """Get the sitemap for a Streaming App connection."""
    ensure_session()
    return get_connect_api().get_connection_sitemap(connection_id)


@mcp.tool(description="Upsert sitemap for a connection (PUT)")
def upsert_connection_sitemap(
    connection_id: str = Field(description="ID of the connection"),
    sitemap_definition: str = Field(description="JSON sitemap definition"),
) -> dict:
    """Create or update the sitemap for a Streaming App connection."""
    ensure_session()
    payload = parse_json_param(sitemap_definition, "sitemap_definition")
    return get_connect_api().upsert_connection_sitemap(connection_id, payload)


# ============================================================
# Connection Objects
# ============================================================

@mcp.tool(description="Get fields for a connection object")
def get_connection_object_fields(
    connection_id: str = Field(description="ID of the connection"),
    resource_name: str = Field(description="Object/resource name"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Get fields for an object in a connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().get_connection_object_fields(connection_id, resource_name, payload=payload)


@mcp.tool(description="Preview records for a connection object")
def preview_connection_object(
    connection_id: str = Field(description="ID of the connection"),
    resource_name: str = Field(description="Object/resource name"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Preview records for an object in a connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().preview_connection_object(connection_id, resource_name, payload=payload)


# ============================================================
# Connection Actions
# ============================================================

@mcp.tool(description="Test connections (bulk/generic)")
def test_connections(
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Test connections using the bulk/generic endpoint."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().test_connections(payload=payload)


@mcp.tool(description="Test a specific connection")
def test_connection(
    connection_id: str = Field(description="ID of the connection"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Test a specific connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().test_connection(connection_id, payload=payload)


@mcp.tool(description="Run a named bulk/generic connections action")
def run_connections_action(
    action_name: str = Field(description="Action command name"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Run a named action using the bulk/generic connections actions endpoint."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().run_connections_action(action_name, payload=payload)


@mcp.tool(description="Run a named action for a specific connection")
def run_connection_action(
    connection_id: str = Field(description="ID of the connection"),
    action_name: str = Field(description="Action command name"),
    request_body: Optional[str] = Field(default=None, description="Optional JSON body for the request"),
) -> dict:
    """Run a named action for a specific connection."""
    ensure_session()
    request_body = resolve_field_default(request_body)
    payload = parse_json_param(request_body, "request_body") if request_body else None
    return get_connect_api().run_connection_action(connection_id, action_name, payload=payload)


@mcp.tool(description="Replace a connection (PUT)")
def replace_connection(
    connection_id: str = Field(description="ID of the connection"),
    connection_definition: str = Field(description="Full JSON connection definition"),
) -> dict:
    """Replace a connection definition."""
    ensure_session()
    payload = parse_json_param(connection_definition, "connection_definition")
    return get_connect_api().replace_connection(connection_id, payload)
