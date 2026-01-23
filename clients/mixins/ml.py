"""ML Models, Document AI, and Semantic Search API mixin for ConnectAPIClient."""


class MLMixin:
    """Mixin providing ML, Document AI, and semantic search methods."""

    # ML Models
    def list_ml_models(self) -> dict:
        """List all ML models."""
        return self._request('GET', '/machine-learning/configured-models')

    def get_ml_model(self, model_name: str) -> dict:
        """Get details for a specific ML model."""
        return self._request('GET', f'/machine-learning/configured-models/{model_name}')

    def get_prediction(self, model_name: str, input_data: dict) -> dict:
        """Get predictions from an ML model."""
        payload = {"configuredModelId": model_name}
        if input_data:
            payload.update(input_data)
        return self._request('POST', '/machine-learning/predict', json_data=payload)

    def list_model_artifacts(self) -> dict:
        """List all model artifacts."""
        return self._request('GET', '/machine-learning/model-artifacts')

    def get_model_artifact(self, artifact_name: str) -> dict:
        """Get details for a model artifact."""
        return self._request('GET', f'/machine-learning/model-artifacts/{artifact_name}')

    def update_ml_model(self, model_name: str, updates: dict) -> dict:
        """Update an ML model."""
        return self._request('PATCH', f'/machine-learning/configured-models/{model_name}', json_data=updates)

    def delete_ml_model(self, model_name: str) -> dict:
        """Delete an ML model."""
        return self._request('DELETE', f'/machine-learning/configured-models/{model_name}')

    def update_model_artifact(self, artifact_name: str, updates: dict) -> dict:
        """Update a model artifact."""
        return self._request('PATCH', f'/machine-learning/model-artifacts/{artifact_name}', json_data=updates)

    def delete_model_artifact(self, artifact_name: str) -> dict:
        """Delete a model artifact."""
        return self._request('DELETE', f'/machine-learning/model-artifacts/{artifact_name}')

    # ML Data Alerts
    def create_data_alert(self, alert_definition: dict) -> dict:
        """Create a new data alert."""
        return self._request('POST', '/machine-learning/alerts', json_data=alert_definition)

    def update_data_alert(self, alert_id: str, updates: dict) -> dict:
        """Partially update an existing data alert."""
        return self._request('PATCH', f'/machine-learning/alerts/{alert_id}', json_data=updates)

    # ML Model Setup Versions / Partitions
    def list_model_setup_versions(self, model_setup_id_or_name: str) -> dict:
        """List setup versions for a model setup."""
        return self._request('GET', f'/machine-learning/model-setups/{model_setup_id_or_name}/setup-versions')

    def create_model_setup_version(self, model_setup_id_or_name: str, definition: dict) -> dict:
        """Create a setup version for a model setup."""
        return self._request(
            'POST',
            f'/machine-learning/model-setups/{model_setup_id_or_name}/setup-versions',
            json_data=definition,
        )

    def get_model_setup_version(self, model_setup_id_or_name: str, model_setup_version_id: str) -> dict:
        """Get a specific setup version for a model setup."""
        return self._request(
            'GET',
            f'/machine-learning/model-setups/{model_setup_id_or_name}/setup-versions/{model_setup_version_id}',
        )

    def update_model_setup_version(self, model_setup_id_or_name: str, model_setup_version_id: str, updates: dict) -> dict:
        """Update a setup version for a model setup."""
        return self._request(
            'PATCH',
            f'/machine-learning/model-setups/{model_setup_id_or_name}/setup-versions/{model_setup_version_id}',
            json_data=updates,
        )

    def list_model_setup_partitions(self, model_setup_id_or_name: str, model_setup_version_id: str) -> dict:
        """List partitions for a model setup version."""
        return self._request(
            'GET',
            f'/machine-learning/model-setups/{model_setup_id_or_name}/setup-versions/{model_setup_version_id}/partitions',
        )

    def get_model_setup_partition(
        self,
        model_setup_id_or_name: str,
        model_setup_version_id: str,
        model_setup_partition_id: str,
    ) -> dict:
        """Get a specific partition for a model setup version."""
        return self._request(
            'GET',
            f'/machine-learning/model-setups/{model_setup_id_or_name}/setup-versions/{model_setup_version_id}/partitions/{model_setup_partition_id}',
        )

    # Document AI
    def list_document_ai_configs(self) -> dict:
        """List all Document AI configurations."""
        return self._request('GET', '/document-processing/configurations')

    def get_document_ai_config(self, config_id: str) -> dict:
        """Get a specific Document AI configuration."""
        return self._request('GET', f'/document-processing/configurations/{config_id}')

    def extract_document_data(self, config_name: str, document_data: dict) -> dict:
        """Extract data from a document using Document AI."""
        return self._request(
            'POST',
            '/document-processing/actions/extract-data',
            json_data={"configName": config_name, **document_data}
        )

    def create_document_ai_config(self, config_definition: dict) -> dict:
        """Create a new Document AI configuration."""
        return self._request('POST', '/document-processing/configurations', json_data=config_definition)

    def update_document_ai_config(self, config_id: str, updates: dict) -> dict:
        """Update a Document AI configuration."""
        return self._request('PATCH', f'/document-processing/configurations/{config_id}', json_data=updates)

    def delete_document_ai_config(self, config_id: str) -> dict:
        """Delete a Document AI configuration."""
        return self._request('DELETE', f'/document-processing/configurations/{config_id}')

    def run_document_ai(self, config_id: str) -> dict:
        """Run Document AI processing for a configuration."""
        return self._request('POST', f'/document-processing/configurations/{config_id}/actions/run', json_data={})

    def generate_document_schema(self, request_data: dict) -> dict:
        """Generate a schema from a sample document."""
        return self._request('POST', '/document-processing/actions/generate-schema', json_data=request_data)

    def get_document_ai_global_config(self) -> dict:
        """Get Document AI global configuration."""
        return self._request('GET', '/document-processing/global-config')

    # Semantic Search
    def list_semantic_searches(self) -> dict:
        """List all semantic search indexes."""
        return self._request('GET', '/search-index')

    def get_semantic_search(self, search_name: str) -> dict:
        """Get details for a semantic search index."""
        return self._request('GET', f'/search-index/{search_name}')

    def get_semantic_search_config(self) -> dict:
        """Get the global semantic search configuration."""
        return self._request('GET', '/search-index/config')

    def create_semantic_search(self, search_definition: dict) -> dict:
        """Create a new semantic search index."""
        return self._request('POST', '/search-index', json_data=search_definition)

    def update_semantic_search(self, search_id: str, updates: dict) -> dict:
        """Update a semantic search index."""
        return self._request('PATCH', f'/search-index/{search_id}', json_data=updates)

    def delete_semantic_search(self, search_id: str) -> dict:
        """Delete a semantic search index."""
        return self._request('DELETE', f'/search-index/{search_id}')
