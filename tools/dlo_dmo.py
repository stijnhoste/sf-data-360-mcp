"""
Data Lake Object (DLO) and Data Model Object (DMO) tools.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param, resolve_field_default


# ============================================================
# Data Lake Objects (DLOs) - Raw ingested data
# ============================================================

@mcp.tool(description="List all Data Lake Objects (raw ingested data)")
def list_data_lake_objects() -> dict:
    """List all DLOs in the Data Cloud instance."""
    ensure_session()
    return get_connect_api().list_data_lake_objects()


@mcp.tool(description="Get details for a specific Data Lake Object")
def get_data_lake_object(
    object_name: str = Field(description="Name of the DLO"),
) -> dict:
    """Get DLO schema and configuration."""
    ensure_session()
    return get_connect_api().get_data_lake_object(object_name)


@mcp.tool(description="Update a Data Lake Object")
def update_data_lake_object(
    object_name: str = Field(description="Name of the DLO to update"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update DLO properties."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_data_lake_object(object_name, update_data)


@mcp.tool(description="Delete a Data Lake Object")
def delete_data_lake_object(
    object_name: str = Field(description="Name of the DLO to delete"),
) -> dict:
    """Delete a DLO permanently."""
    ensure_session()
    return get_connect_api().delete_data_lake_object(object_name)


@mcp.tool(description="Create a Data Lake Object")
def create_data_lake_object(
    object_definition: str = Field(description="JSON DLO definition"),
) -> dict:
    """Create a new Data Lake Object."""
    ensure_session()
    definition = parse_json_param(object_definition, "object_definition")
    return get_connect_api().create_data_lake_object(definition)


# ============================================================
# Data Model Objects (DMOs) - Canonical entities
# ============================================================

@mcp.tool(description="List all Data Model Objects (canonical entities)")
def list_data_model_objects() -> dict:
    """List all DMOs in the Data Cloud instance."""
    ensure_session()
    return get_connect_api().list_data_model_objects()


@mcp.tool(description="Get details for a specific Data Model Object")
def get_data_model_object(
    object_name: str = Field(description="Name of the DMO"),
) -> dict:
    """Get DMO schema and configuration."""
    ensure_session()
    return get_connect_api().get_data_model_object(object_name)


@mcp.tool(description="Create a Data Model Object")
def create_data_model_object(
    object_definition: str = Field(description="JSON DMO definition"),
) -> dict:
    """Create a new Data Model Object."""
    ensure_session()
    definition = parse_json_param(object_definition, "object_definition")
    return get_connect_api().create_data_model_object(definition)


@mcp.tool(description="Update a Data Model Object")
def update_data_model_object(
    object_name: str = Field(description="Name of the DMO to update"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update DMO properties."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_data_model_object(object_name, update_data)


@mcp.tool(description="Delete a Data Model Object")
def delete_data_model_object(
    object_name: str = Field(description="Name of the DMO to delete"),
) -> dict:
    """Delete a DMO permanently."""
    ensure_session()
    return get_connect_api().delete_data_model_object(object_name)


@mcp.tool(description="Delete a DLO-to-DMO mapping")
def delete_dmo_mapping(
    mapping_name: str = Field(description="Name of the mapping to delete"),
) -> dict:
    """Delete a DLO-to-DMO mapping (object source/target map)."""
    ensure_session()
    return get_connect_api().delete_dmo_mapping(mapping_name)


@mcp.tool(description="List DLO-to-DMO mappings for a target DMO")
def list_data_model_object_mappings(
    dmo_developer_name: str = Field(description="Developer name of the target DMO"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
    dlo_developer_name: Optional[str] = Field(default=None, description="Optional developer name of the source DLO"),
) -> dict:
    """List mappings associated with a target DMO."""
    ensure_session()
    return get_connect_api().list_data_model_object_mappings(
        dmo_developer_name=dmo_developer_name,
        dataspace=dataspace,
        dlo_developer_name=dlo_developer_name,
    )


@mcp.tool(description="Get details of a specific DLO-to-DMO mapping")
def get_data_model_object_mapping(
    mapping_name: str = Field(description="objectSourceTargetMapDeveloperName"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
) -> dict:
    """Get the details of a specific DMO mapping."""
    ensure_session()
    return get_connect_api().get_data_model_object_mapping(mapping_name, dataspace=dataspace)


@mcp.tool(description="Create a DLO-to-DMO mapping")
def create_data_model_object_mapping(
    mapping_definition: str = Field(description="JSON mapping definition"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
) -> dict:
    """Create a mapping between a DLO source and a DMO target."""
    ensure_session()
    payload = parse_json_param(mapping_definition, "mapping_definition")
    return get_connect_api().create_data_model_object_mapping(payload, dataspace=dataspace)


@mcp.tool(description="Delete all field mappings for a DLO-to-DMO mapping")
def delete_data_model_field_mappings(
    mapping_name: str = Field(description="objectSourceTargetMapDeveloperName"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
) -> dict:
    """Delete all field mappings for a DLO-to-DMO mapping."""
    ensure_session()
    return get_connect_api().delete_data_model_field_mappings(mapping_name, dataspace=dataspace)


@mcp.tool(description="Add or update field mappings for a DLO-to-DMO mapping")
def update_data_model_field_mappings(
    mapping_name: str = Field(description="objectSourceTargetMapDeveloperName"),
    field_mapping_name: str = Field(description="fieldSourceTargetMapDeveloperName"),
    updates: str = Field(description="JSON body describing the field mappings to add/update"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
) -> dict:
    """Add or update field mappings for a DLO-to-DMO mapping."""
    ensure_session()
    payload = parse_json_param(updates, "updates")
    resolved_dataspace = resolve_field_default(dataspace)
    return get_connect_api().update_data_model_field_mappings(
        mapping_name,
        field_mapping_name,
        payload,
        dataspace=resolved_dataspace,
    )


@mcp.tool(description="Get relationships for a DMO")
def get_dmo_relationships(
    object_name: str = Field(description="Name of the DMO"),
) -> dict:
    """Get relationships defined on a DMO."""
    ensure_session()
    return get_connect_api().get_dmo_relationships(object_name)


@mcp.tool(description="Delete a relationship")
def delete_dmo_relationship(
    relationship_name: str = Field(description="Name of the relationship to delete"),
) -> dict:
    """Delete a relationship."""
    ensure_session()
    return get_connect_api().delete_dmo_relationship(relationship_name)


@mcp.tool(description="Create a DMO relationship")
def create_dmo_relationship(
    object_name: str = Field(description="Name of the DMO"),
    relationship_definition: str = Field(description="JSON relationship definition"),
) -> dict:
    """Create a relationship for a DMO."""
    ensure_session()
    definition = parse_json_param(relationship_definition, "relationship_definition")
    return get_connect_api().create_dmo_relationship(object_name, definition)
