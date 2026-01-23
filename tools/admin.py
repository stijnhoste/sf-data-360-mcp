"""
Admin and monitoring tools - limits, data actions, network routes, data kits.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param, resolve_field_default


# ============================================================
# API Limits and Monitoring
# ============================================================

@mcp.tool(description="Get API limits and usage statistics")
def get_limits() -> dict:
    """Get current API limits and usage."""
    ensure_session()
    return get_connect_api().get_limits()


# ============================================================
# Data Actions
# ============================================================

@mcp.tool(description="List all data actions")
def list_data_actions() -> dict:
    """List all event-driven data actions."""
    ensure_session()
    return get_connect_api().list_data_actions()


# ============================================================
# Data Action Targets
# ============================================================

@mcp.tool(description="List all data action targets")
def list_data_action_targets() -> dict:
    """List all webhook/external targets for data actions."""
    ensure_session()
    return get_connect_api().list_data_action_targets()


@mcp.tool(description="Get a data action target")
def get_data_action_target(
    api_name: str = Field(description="API name of the target"),
) -> dict:
    """Get data action target details."""
    ensure_session()
    return get_connect_api().get_data_action_target(api_name)


@mcp.tool(description="Delete a data action target")
def delete_data_action_target(
    api_name: str = Field(description="API name of the target to delete"),
) -> dict:
    """Delete a data action target."""
    ensure_session()
    return get_connect_api().delete_data_action_target(api_name)


@mcp.tool(description="Get signing key for a data action target")
def get_data_action_target_signing_key(
    api_name: str = Field(description="API name of the target"),
) -> dict:
    """Generate a signing key for webhook authentication."""
    ensure_session()
    return get_connect_api().get_data_action_target_signing_key(api_name)


# ============================================================
# Data Kits
# ============================================================

@mcp.tool(description="Get data kit component dependencies")
def get_data_kit_component_dependencies(
    data_kit_name: str = Field(description="Name of the data kit"),
    component_name: str = Field(description="Name of the component"),
    component_type: str = Field(description="Component type (required by the API), e.g. DataGraph, DataTransform, MarketSegment"),
) -> dict:
    """Get dependencies for a data kit component."""
    ensure_session()
    return get_connect_api().get_data_kit_component_dependencies(data_kit_name, component_name, component_type)


@mcp.tool(description="Get data kit deployment status")
def get_data_kit_deployment_status(
    data_kit_name: str = Field(description="Name of the data kit"),
    component_name: str = Field(description="Name of the component"),
    component_type: str = Field(description="Component type (required by the API), e.g. DataGraph, DataTransform, MarketSegment"),
) -> dict:
    """Get detailed deployment status for a data kit component."""
    ensure_session()
    return get_connect_api().get_data_kit_deployment_status(data_kit_name, component_name, component_type)


@mcp.tool(description="Undeploy data kit components")
def undeploy_data_kit_component(
    data_kit_name: str = Field(description="Developer name of the data kit"),
    undeploy_definition: str = Field(description="JSON undeploy request body"),
    async_mode: bool = Field(default=True, description="Must be true for this endpoint"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace"),
) -> dict:
    """Undeploy components previously deployed from a data kit."""
    ensure_session()
    payload = parse_json_param(undeploy_definition, "undeploy_definition")
    resolved_async_mode = resolve_field_default(async_mode)
    resolved_dataspace = resolve_field_default(dataspace)
    return get_connect_api().undeploy_data_kit_component(
        data_kit_name=data_kit_name,
        undeploy_definition=payload,
        async_mode=resolved_async_mode,
        dataspace=resolved_dataspace,
    )


# ============================================================
# Private Network Routes
# ============================================================

@mcp.tool(description="List all private network routes")
def list_private_network_routes() -> dict:
    """List all private network routes configured for Data Cloud."""
    ensure_session()
    return get_connect_api().list_private_network_routes()


@mcp.tool(description="Get a private network route")
def get_private_network_route(
    route_id: str = Field(description="ID or name of the route"),
) -> dict:
    """Get details for a specific private network route."""
    ensure_session()
    return get_connect_api().get_private_network_route(route_id)


@mcp.tool(description="Create a private network route")
def create_private_network_route(
    route_definition: str = Field(description="JSON route definition"),
) -> dict:
    """Create a new private network route."""
    ensure_session()
    definition = parse_json_param(route_definition, "route_definition")
    return get_connect_api().create_private_network_route(definition)


@mcp.tool(description="Delete a private network route")
def delete_private_network_route(
    route_id: str = Field(description="ID or name of the route to delete"),
) -> dict:
    """Delete a private network route."""
    ensure_session()
    return get_connect_api().delete_private_network_route(route_id)


# ============================================================
# Data Action CRUD
# ============================================================

@mcp.tool(description="Create a data action")
def create_data_action(
    action_definition: str = Field(description="JSON data action definition"),
) -> dict:
    """Create a new data action."""
    ensure_session()
    definition = parse_json_param(action_definition, "action_definition")
    return get_connect_api().create_data_action(definition)


@mcp.tool(description="Create a data action target")
def create_data_action_target(
    target_definition: str = Field(description="JSON target definition"),
) -> dict:
    """Create a new data action target."""
    ensure_session()
    definition = parse_json_param(target_definition, "target_definition")
    return get_connect_api().create_data_action_target(definition)


@mcp.tool(description="Get a specific data action")
def get_data_action(
    api_name: str = Field(description="API name of the data action"),
) -> dict:
    """Get details for a specific data action."""
    ensure_session()
    return get_connect_api().get_data_action(api_name)


@mcp.tool(description="Update a data action")
def update_data_action(
    api_name: str = Field(description="API name of the data action"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a data action."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_data_action(api_name, update_data)


@mcp.tool(description="Delete a data action")
def delete_data_action(
    api_name: str = Field(description="API name of the data action to delete"),
) -> dict:
    """Delete a data action."""
    ensure_session()
    return get_connect_api().delete_data_action(api_name)
