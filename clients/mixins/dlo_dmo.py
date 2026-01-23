"""Data Lake Objects and Data Model Objects API mixin for ConnectAPIClient."""


class DLODMOMixin:
    """Mixin providing DLO and DMO management methods."""

    # Data Lake Objects (DLOs)
    def list_data_lake_objects(self) -> dict:
        """List all Data Lake Objects."""
        return self._request('GET', '/data-lake-objects')

    def get_data_lake_object(self, object_name: str) -> dict:
        """Get details for a specific DLO."""
        return self._request('GET', f'/data-lake-objects/{object_name}')

    def create_data_lake_object(self, object_definition: dict) -> dict:
        """Create a new DLO."""
        return self._request('POST', '/data-lake-objects', json_data=object_definition)

    def update_data_lake_object(self, object_name: str, updates: dict) -> dict:
        """Update a DLO."""
        return self._request('PATCH', f'/data-lake-objects/{object_name}', json_data=updates)

    def delete_data_lake_object(self, object_name: str) -> dict:
        """Delete a DLO."""
        return self._request('DELETE', f'/data-lake-objects/{object_name}')

    # Data Model Objects (DMOs)
    def list_data_model_objects(self) -> dict:
        """List all Data Model Objects."""
        return self._request('GET', '/data-model-objects')

    def get_data_model_object(self, object_name: str) -> dict:
        """Get details for a specific DMO."""
        return self._request('GET', f'/data-model-objects/{object_name}')

    def create_data_model_object(self, object_definition: dict) -> dict:
        """Create a new DMO."""
        return self._request('POST', '/data-model-objects', json_data=object_definition)

    def update_data_model_object(self, object_name: str, updates: dict) -> dict:
        """Update a DMO."""
        return self._request('PATCH', f'/data-model-objects/{object_name}', json_data=updates)

    def delete_data_model_object(self, object_name: str) -> dict:
        """Delete a DMO."""
        return self._request('DELETE', f'/data-model-objects/{object_name}')

    # ============================================================
    # Data Model Object mappings (DLO <-> DMO)
    # ============================================================

    def list_data_model_object_mappings(
        self,
        dmo_developer_name: str,
        dataspace: str | None = None,
        dlo_developer_name: str | None = None,
    ) -> dict:
        """Get mappings associated with a target DMO."""
        params: dict = {"dmoDeveloperName": dmo_developer_name}
        if dataspace:
            params["dataspace"] = dataspace
        if dlo_developer_name:
            params["dloDeveloperName"] = dlo_developer_name
        return self._request('GET', '/data-model-object-mappings', params=params)

    def create_data_model_object_mapping(self, mapping_definition: dict, dataspace: str | None = None) -> dict:
        """Create a mapping between a DLO source and a DMO target."""
        params = {"dataspace": dataspace} if dataspace else None
        return self._request('POST', '/data-model-object-mappings', params=params, json_data=mapping_definition)

    def get_data_model_object_mapping(self, object_source_target_map_developer_name: str, dataspace: str | None = None) -> dict:
        """Get the details of a specific DMO mapping."""
        params = {"dataspace": dataspace} if dataspace else None
        return self._request(
            'GET',
            f'/data-model-object-mappings/{object_source_target_map_developer_name}',
            params=params,
        )

    def delete_dmo_mapping(self, mapping_name: str, dataspace: str | None = None) -> dict:
        """Delete a DLO-to-DMO object mapping (objectSourceTargetMapDeveloperName)."""
        params = {"dataspace": dataspace} if dataspace else None
        return self._request(
            'DELETE',
            f'/data-model-object-mappings/{mapping_name}',
            params=params,
        )

    def delete_data_model_field_mappings(self, object_source_target_map_developer_name: str, dataspace: str | None = None) -> dict:
        """Delete all field mappings for a DLO-to-DMO object mapping."""
        params = {"dataspace": dataspace} if dataspace else None
        return self._request(
            'DELETE',
            f'/data-model-object-mappings/{object_source_target_map_developer_name}/field-mappings',
            params=params,
        )

    def update_data_model_field_mappings(
        self,
        object_source_target_map_developer_name: str,
        field_source_target_map_developer_name: str,
        updates: dict,
        dataspace: str | None = None,
    ) -> dict:
        """Add or update field mappings for a DLO-to-DMO object mapping."""
        params = {"dataspace": dataspace} if dataspace else None
        return self._request(
            'PATCH',
            f'/data-model-object-mappings/{object_source_target_map_developer_name}/field-mappings/{field_source_target_map_developer_name}',
            params=params,
            json_data=updates,
        )

    def get_dmo_relationships(self, object_name: str) -> dict:
        """Get relationships for a DMO."""
        return self._request('GET', f'/data-model-objects/{object_name}/relationships')

    def create_dmo_relationship(self, object_name: str, relationship_definition: dict) -> dict:
        """Create a relationship for a DMO."""
        return self._request('POST', f'/data-model-objects/{object_name}/relationships', json_data=relationship_definition)

    def delete_dmo_relationship(self, relationship_name: str) -> dict:
        """Delete a relationship."""
        return self._request('DELETE', f'/data-model-objects/relationships/{relationship_name}')
