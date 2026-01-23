"""
Machine Learning and AI tools - models, predictions, Document AI, and semantic search.
"""
from typing import Optional
from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param


# ============================================================
# ML Models
# ============================================================

@mcp.tool(description="List all ML models")
def list_ml_models() -> dict:
    """List all configured ML models."""
    ensure_session()
    return get_connect_api().list_ml_models()


@mcp.tool(description="Get details for a specific ML model")
def get_ml_model(
    model_name: str = Field(description="Name of the ML model"),
) -> dict:
    """Get ML model configuration and details."""
    ensure_session()
    return get_connect_api().get_ml_model(model_name)


@mcp.tool(description="Update an ML model")
def update_ml_model(
    model_name: str = Field(description="Name of the model to update"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update ML model configuration."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_ml_model(model_name, update_data)


@mcp.tool(description="Delete an ML model")
def delete_ml_model(
    model_name: str = Field(description="Name of the model to delete"),
) -> dict:
    """Delete an ML model."""
    ensure_session()
    return get_connect_api().delete_ml_model(model_name)


@mcp.tool(description="Get predictions from an ML model")
def get_prediction(
    model_name: str = Field(description="Name of the ML model"),
    input_data: str = Field(description="JSON input data for prediction"),
) -> dict:
    """Get predictions from an ML model."""
    ensure_session()
    data = parse_json_param(input_data, "input_data")
    return get_connect_api().get_prediction(model_name, data)


# ============================================================
# Model Artifacts
# ============================================================

@mcp.tool(description="List all model artifacts")
def list_model_artifacts() -> dict:
    """List all ML model artifacts."""
    ensure_session()
    return get_connect_api().list_model_artifacts()


@mcp.tool(description="Get a specific model artifact")
def get_model_artifact(
    artifact_name: str = Field(description="Name of the artifact"),
) -> dict:
    """Get model artifact details."""
    ensure_session()
    return get_connect_api().get_model_artifact(artifact_name)


@mcp.tool(description="Update a model artifact")
def update_model_artifact(
    artifact_name: str = Field(description="Name of the artifact to update"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a model artifact."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_model_artifact(artifact_name, update_data)


@mcp.tool(description="Delete a model artifact")
def delete_model_artifact(
    artifact_name: str = Field(description="Name of the artifact to delete"),
) -> dict:
    """Delete a model artifact."""
    ensure_session()
    return get_connect_api().delete_model_artifact(artifact_name)


# ============================================================
# ML Data Alerts
# ============================================================

@mcp.tool(description="Create a machine learning data alert")
def create_data_alert(
    alert_definition: str = Field(description="JSON data alert definition"),
) -> dict:
    """Create a new data alert."""
    ensure_session()
    payload = parse_json_param(alert_definition, "alert_definition")
    return get_connect_api().create_data_alert(payload)


@mcp.tool(description="Update a machine learning data alert")
def update_data_alert(
    alert_id: str = Field(description="ID of the data alert"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Partially update an existing data alert."""
    ensure_session()
    payload = parse_json_param(updates, "updates")
    return get_connect_api().update_data_alert(alert_id, payload)


# ============================================================
# Model Setup Versions / Partitions
# ============================================================

@mcp.tool(description="List model setup versions")
def list_model_setup_versions(
    model_setup_id_or_name: str = Field(description="Model setup ID or name"),
) -> dict:
    """List setup versions for a model setup."""
    ensure_session()
    return get_connect_api().list_model_setup_versions(model_setup_id_or_name)


@mcp.tool(description="Create a model setup version")
def create_model_setup_version(
    model_setup_id_or_name: str = Field(description="Model setup ID or name"),
    definition: str = Field(description="JSON setup version definition"),
) -> dict:
    """Create a setup version for a model setup."""
    ensure_session()
    payload = parse_json_param(definition, "definition")
    return get_connect_api().create_model_setup_version(model_setup_id_or_name, payload)


@mcp.tool(description="Get a model setup version")
def get_model_setup_version(
    model_setup_id_or_name: str = Field(description="Model setup ID or name"),
    model_setup_version_id: str = Field(description="Model setup version ID"),
) -> dict:
    """Get a specific setup version for a model setup."""
    ensure_session()
    return get_connect_api().get_model_setup_version(model_setup_id_or_name, model_setup_version_id)


@mcp.tool(description="Update a model setup version")
def update_model_setup_version(
    model_setup_id_or_name: str = Field(description="Model setup ID or name"),
    model_setup_version_id: str = Field(description="Model setup version ID"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a setup version for a model setup."""
    ensure_session()
    payload = parse_json_param(updates, "updates")
    return get_connect_api().update_model_setup_version(model_setup_id_or_name, model_setup_version_id, payload)


@mcp.tool(description="List model setup partitions")
def list_model_setup_partitions(
    model_setup_id_or_name: str = Field(description="Model setup ID or name"),
    model_setup_version_id: str = Field(description="Model setup version ID"),
) -> dict:
    """List partitions for a model setup version."""
    ensure_session()
    return get_connect_api().list_model_setup_partitions(model_setup_id_or_name, model_setup_version_id)


@mcp.tool(description="Get a model setup partition")
def get_model_setup_partition(
    model_setup_id_or_name: str = Field(description="Model setup ID or name"),
    model_setup_version_id: str = Field(description="Model setup version ID"),
    model_setup_partition_id: str = Field(description="Model setup partition ID"),
) -> dict:
    """Get a specific partition for a model setup version."""
    ensure_session()
    return get_connect_api().get_model_setup_partition(
        model_setup_id_or_name,
        model_setup_version_id,
        model_setup_partition_id,
    )


# ============================================================
# Document AI
# ============================================================

@mcp.tool(description="List all Document AI configurations")
def list_document_ai_configs() -> dict:
    """List all Document AI configurations."""
    ensure_session()
    return get_connect_api().list_document_ai_configs()


@mcp.tool(description="Get a Document AI configuration")
def get_document_ai_config(
    config_id: str = Field(description="ID of the Document AI configuration"),
) -> dict:
    """Get Document AI configuration details."""
    ensure_session()
    return get_connect_api().get_document_ai_config(config_id)


@mcp.tool(description="Update a Document AI configuration")
def update_document_ai_config(
    config_id: str = Field(description="ID of the configuration to update"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a Document AI configuration."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_document_ai_config(config_id, update_data)


@mcp.tool(description="Delete a Document AI configuration")
def delete_document_ai_config(
    config_id: str = Field(description="ID of the configuration to delete"),
) -> dict:
    """Delete a Document AI configuration."""
    ensure_session()
    return get_connect_api().delete_document_ai_config(config_id)


@mcp.tool(description="Run Document AI extraction")
def run_document_ai(
    config_id: str = Field(description="ID of the Document AI configuration"),
) -> dict:
    """Run Document AI extraction job."""
    ensure_session()
    return get_connect_api().run_document_ai(config_id)


@mcp.tool(description="Extract data from a document using Document AI")
def extract_document_data(
    config_name: str = Field(description="Name of the Document AI configuration"),
    document_data: str = Field(description="JSON-encoded document content and metadata"),
) -> dict:
    """Extract structured data from a document."""
    ensure_session()
    data = parse_json_param(document_data, "document_data")
    return get_connect_api().extract_document_data(config_name, data)


@mcp.tool(description="Generate schema from a document")
def generate_document_schema(
    request_data: str = Field(description="JSON request for schema generation"),
) -> dict:
    """Generate a schema from a sample document."""
    ensure_session()
    data = parse_json_param(request_data, "request_data")
    return get_connect_api().generate_document_schema(data)


@mcp.tool(description="Get Document AI global configuration")
def get_document_ai_global_config() -> dict:
    """Get global Document AI settings."""
    ensure_session()
    return get_connect_api().get_document_ai_global_config()


# ============================================================
# Semantic Search
# ============================================================

@mcp.tool(description="List all semantic search configurations")
def list_semantic_searches() -> dict:
    """List all semantic search indexes."""
    ensure_session()
    return get_connect_api().list_semantic_searches()


@mcp.tool(description="Get details for a specific semantic search")
def get_semantic_search(
    search_name: str = Field(description="Name or ID of the semantic search"),
) -> dict:
    """Get semantic search configuration."""
    ensure_session()
    return get_connect_api().get_semantic_search(search_name)


@mcp.tool(description="Update a semantic search index")
def update_semantic_search(
    search_id: str = Field(description="ID of the search index to update"),
    updates: str = Field(description="JSON object with fields to update"),
) -> dict:
    """Update a semantic search index."""
    ensure_session()
    update_data = parse_json_param(updates, "updates")
    return get_connect_api().update_semantic_search(search_id, update_data)


@mcp.tool(description="Create a semantic search index")
def create_semantic_search(
    search_definition: str = Field(description="JSON semantic search definition"),
) -> dict:
    """Create a new semantic search index."""
    ensure_session()
    payload = parse_json_param(search_definition, "search_definition")
    return get_connect_api().create_semantic_search(payload)


@mcp.tool(description="Delete a semantic search index")
def delete_semantic_search(
    search_id: str = Field(description="ID of the search index to delete"),
) -> dict:
    """Delete a semantic search index."""
    ensure_session()
    return get_connect_api().delete_semantic_search(search_id)


@mcp.tool(description="Get global semantic search configuration")
def get_semantic_search_config() -> dict:
    """Get global semantic search settings."""
    ensure_session()
    return get_connect_api().get_semantic_search_config()
