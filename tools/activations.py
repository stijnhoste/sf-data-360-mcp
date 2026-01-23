"""
Activation tools - manage activations and activation targets.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param


# ============================================================
# Activation Targets
# ============================================================

@mcp.tool(description="List all activation targets")
def list_activation_targets() -> dict:
    """List available activation targets (destinations)."""
    ensure_session()
    return get_connect_api().list_activation_targets()


@mcp.tool(description="Get details for a specific activation target")
def get_activation_target(
    target_id: str = Field(description="ID or developer name of the activation target"),
) -> dict:
    """Get activation target configuration."""
    ensure_session()
    return get_connect_api().get_activation_target(target_id)


@mcp.tool(description="Create an activation target")
def create_activation_target(
    target_definition: str = Field(description="JSON activation target definition"),
) -> dict:
    """Create an activation target."""
    ensure_session()
    payload = parse_json_param(target_definition, "target_definition")
    return get_connect_api().create_activation_target(payload)


@mcp.tool(description="Update an activation target")
def update_activation_target(
    target_id: str = Field(description="ID or developer name of the activation target"),
    updates: str = Field(description="JSON activation target definition (fields to update)"),
) -> dict:
    """Update an activation target."""
    ensure_session()
    payload = parse_json_param(updates, "updates")
    return get_connect_api().update_activation_target(target_id, payload)


@mcp.tool(description="List activation external platforms")
def list_activation_external_platforms() -> dict:
    """Get a list of activation external platforms."""
    ensure_session()
    return get_connect_api().list_activation_external_platforms()


# ============================================================
# Activations
# ============================================================

@mcp.tool(description="List all activations")
def list_activations() -> dict:
    """List all segment activations."""
    ensure_session()
    return get_connect_api().list_activations()


@mcp.tool(description="Get details for a specific activation")
def get_activation(
    activation_id: str = Field(description="ID of the activation"),
) -> dict:
    """Get activation configuration and status."""
    ensure_session()
    return get_connect_api().get_activation(activation_id)


@mcp.tool(description="Update an activation")
def update_activation(
    activation_id: str = Field(description="ID of the activation"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update activation configuration."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_activation(activation_id, update_data)


@mcp.tool(description="Delete an activation")
def delete_activation(
    activation_id: str = Field(description="ID of the activation to delete"),
) -> dict:
    """Delete an activation permanently."""
    ensure_session()
    return get_connect_api().delete_activation(activation_id)


@mcp.tool(description="Get activation audience data")
def get_activation_data(
    activation_id: str = Field(description="ID of the activation"),
    limit: Optional[int] = Field(default=None, description="Maximum number of records to return"),
    offset: Optional[int] = Field(default=None, description="Number of rows to skip before returning results"),
) -> dict:
    """Get audience data for an activation."""
    ensure_session()
    return get_connect_api().get_audience_records(activation_id, limit=limit, offset=offset)


@mcp.tool(description="Create an activation")
def create_activation(
    activation_definition: str = Field(description="JSON activation definition"),
) -> dict:
    """Create a new activation to publish segment data to a target."""
    ensure_session()
    definition = parse_json_param(activation_definition, "activation_definition")
    return get_connect_api().create_activation(definition)

