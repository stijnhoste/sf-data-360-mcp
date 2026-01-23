"""
Data Clean Room tools - collaborations, providers, templates, specifications.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param, resolve_field_default


@mcp.tool(description="List data clean room collaborations")
def list_data_clean_room_collaborations(
    filters: Optional[str] = Field(default=None, description="Optional filters string"),
    limit: Optional[int] = Field(default=None, description="Maximum number of items to return"),
    offset: Optional[int] = Field(default=None, description="Number of rows to skip"),
    order_by: Optional[str] = Field(default=None, description="Sort order, e.g. createdDate DESC"),
) -> dict:
    """Get a list of data clean room collaborations."""
    ensure_session()
    params = {}
    if resolve_field_default(filters) is not None:
        params["filters"] = resolve_field_default(filters)
    if resolve_field_default(limit) is not None:
        params["limit"] = resolve_field_default(limit)
    if resolve_field_default(offset) is not None:
        params["offset"] = resolve_field_default(offset)
    if resolve_field_default(order_by) is not None:
        params["orderBy"] = resolve_field_default(order_by)
    return get_connect_api().list_data_clean_room_collaborations(params=params or None)


@mcp.tool(description="Create a data clean room collaboration")
def create_data_clean_room_collaboration(
    collaboration_definition: str = Field(description="JSON collaboration definition"),
) -> dict:
    """Create a new data clean room collaboration."""
    ensure_session()
    payload = parse_json_param(collaboration_definition, "collaboration_definition")
    return get_connect_api().create_data_clean_room_collaboration(payload)


@mcp.tool(description="Accept a data clean room collaboration invitation")
def accept_data_clean_room_collaboration_invitation(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
    payload: str = Field(description="JSON accept-invitation payload"),
) -> dict:
    """Accept an invitation for a data clean room collaboration."""
    ensure_session()
    body = parse_json_param(payload, "payload")
    return get_connect_api().accept_data_clean_room_collaboration_invitation(collaboration_id_or_api_name, body)


@mcp.tool(description="Reject a data clean room collaboration invitation")
def reject_data_clean_room_collaboration_invitation(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
    payload: str = Field(description="JSON reject-invitation payload"),
) -> dict:
    """Reject an invitation for a data clean room collaboration."""
    ensure_session()
    body = parse_json_param(payload, "payload")
    return get_connect_api().reject_data_clean_room_collaboration_invitation(collaboration_id_or_api_name, body)


@mcp.tool(description="Run a data clean room collaboration")
def run_data_clean_room_collaboration(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
    payload: str = Field(description="JSON run payload"),
) -> dict:
    """Run a data clean room collaboration."""
    ensure_session()
    body = parse_json_param(payload, "payload")
    return get_connect_api().run_data_clean_room_collaboration(collaboration_id_or_api_name, body)


@mcp.tool(description="List data clean room collaboration jobs")
def list_data_clean_room_collaboration_jobs(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
) -> dict:
    """Get jobs for a data clean room collaboration."""
    ensure_session()
    params_value = resolve_field_default(params)
    params_obj = parse_json_param(params_value, "params") if params_value else None
    return get_connect_api().list_data_clean_room_collaboration_jobs(collaboration_id_or_api_name, params=params_obj)


@mcp.tool(description="List data clean room providers")
def list_data_clean_room_providers(
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
) -> dict:
    """Get a list of data clean room providers."""
    ensure_session()
    params_value = resolve_field_default(params)
    params_obj = parse_json_param(params_value, "params") if params_value else None
    return get_connect_api().list_data_clean_room_providers(params=params_obj)


@mcp.tool(description="Get a data clean room provider")
def get_data_clean_room_provider(
    provider_id_or_api_name: str = Field(description="Provider ID or developer name"),
) -> dict:
    """Get a data clean room provider."""
    ensure_session()
    return get_connect_api().get_data_clean_room_provider(provider_id_or_api_name)


@mcp.tool(description="Create a data clean room provider")
def create_data_clean_room_provider(
    provider_definition: str = Field(description="JSON provider definition"),
) -> dict:
    """Create a new data clean room provider."""
    ensure_session()
    payload = parse_json_param(provider_definition, "provider_definition")
    return get_connect_api().create_data_clean_room_provider(payload)


@mcp.tool(description="List provider templates for a data clean room provider")
def list_data_clean_room_provider_templates(
    provider_id_or_api_name: str = Field(description="Provider ID or developer name"),
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
) -> dict:
    """Get templates for a provider."""
    ensure_session()
    params_value = resolve_field_default(params)
    params_obj = parse_json_param(params_value, "params") if params_value else None
    return get_connect_api().list_data_clean_room_provider_templates(provider_id_or_api_name, params=params_obj)


@mcp.tool(description="List data clean room templates")
def list_data_clean_room_templates(
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
) -> dict:
    """Get a list of data clean room templates."""
    ensure_session()
    params_value = resolve_field_default(params)
    params_obj = parse_json_param(params_value, "params") if params_value else None
    return get_connect_api().list_data_clean_room_templates(params=params_obj)


@mcp.tool(description="List data clean room specifications")
def list_data_clean_room_specifications(
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
) -> dict:
    """Get a list of data clean room specifications."""
    ensure_session()
    params_value = resolve_field_default(params)
    params_obj = parse_json_param(params_value, "params") if params_value else None
    return get_connect_api().list_data_clean_room_specifications(params=params_obj)


@mcp.tool(description="Create a data clean room specification")
def create_data_clean_room_specification(
    specification_definition: str = Field(description="JSON specification definition"),
) -> dict:
    """Create a new data clean room specification."""
    ensure_session()
    payload = parse_json_param(specification_definition, "specification_definition")
    return get_connect_api().create_data_clean_room_specification(payload)


# ============================================================
# Additional Collaboration Endpoints
# ============================================================

@mcp.tool(description="Get a data clean room collaboration")
def get_data_clean_room_collaboration(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
) -> dict:
    """Get a specific data clean room collaboration."""
    ensure_session()
    return get_connect_api().get_data_clean_room_collaboration(collaboration_id_or_api_name)


@mcp.tool(description="Update a data clean room collaboration")
def update_data_clean_room_collaboration(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a data clean room collaboration."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_data_clean_room_collaboration(collaboration_id_or_api_name, update_data)


@mcp.tool(description="Delete a data clean room collaboration")
def delete_data_clean_room_collaboration(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
) -> dict:
    """Delete a data clean room collaboration."""
    ensure_session()
    return get_connect_api().delete_data_clean_room_collaboration(collaboration_id_or_api_name)


@mcp.tool(description="Get a data clean room query job")
def get_data_clean_room_query_job(
    collaboration_id_or_api_name: str = Field(description="Collaboration ID or developer name"),
    job_id: str = Field(description="Job ID"),
) -> dict:
    """Get a specific query job for a data clean room collaboration."""
    ensure_session()
    return get_connect_api().get_data_clean_room_query_job(collaboration_id_or_api_name, job_id)


# ============================================================
# Additional Provider Endpoints
# ============================================================

@mcp.tool(description="Update a data clean room provider")
def update_data_clean_room_provider(
    provider_id_or_api_name: str = Field(description="Provider ID or developer name"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a data clean room provider."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_data_clean_room_provider(provider_id_or_api_name, update_data)


@mcp.tool(description="Delete a data clean room provider")
def delete_data_clean_room_provider(
    provider_id_or_api_name: str = Field(description="Provider ID or developer name"),
) -> dict:
    """Delete a data clean room provider."""
    ensure_session()
    return get_connect_api().delete_data_clean_room_provider(provider_id_or_api_name)

