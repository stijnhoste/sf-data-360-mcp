"""
Data stream tools - manage data ingestion streams.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param, resolve_field_default


@mcp.tool(description="List all data streams")
def list_data_streams() -> dict:
    """List all data ingestion streams."""
    ensure_session()
    return get_connect_api().list_data_streams()


@mcp.tool(description="Get details for a specific data stream")
def get_data_stream(
    stream_name: str = Field(description="Name or ID of the data stream"),
) -> dict:
    """Get data stream configuration and status."""
    ensure_session()
    return get_connect_api().get_data_stream(stream_name)


@mcp.tool(description="Update a data stream")
def update_data_stream(
    stream_name: str = Field(description="Name or ID of the data stream"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update data stream configuration."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_data_stream(stream_name, update_data)


@mcp.tool(description="Delete a data stream")
def delete_data_stream(
    stream_name: str = Field(description="Name or ID of the data stream to delete"),
) -> dict:
    """Delete a data stream permanently."""
    ensure_session()
    return get_connect_api().delete_data_stream(stream_name)


@mcp.tool(description="Run a data stream")
def run_data_stream(
    stream_name: str = Field(description="Record ID or developer name of the data stream"),
    interactive: Optional[bool] = Field(default=None, description="Whether to execute fast forward conversion"),
) -> dict:
    """Start a data stream run to ingest data and refresh the DLO."""
    ensure_session()
    return get_connect_api().run_data_stream(stream_name, interactive=resolve_field_default(interactive))


@mcp.tool(description="Create a data stream")
def create_data_stream(
    stream_definition: str = Field(description="JSON data stream definition"),
) -> dict:
    """Create a new data stream for ingestion."""
    ensure_session()
    definition = parse_json_param(stream_definition, "stream_definition")
    return get_connect_api().create_data_stream(definition)
