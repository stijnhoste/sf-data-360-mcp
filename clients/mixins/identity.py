"""Identity Resolution API mixin for ConnectAPIClient."""


class IdentityMixin:
    """Mixin providing identity resolution methods."""

    def list_identity_rulesets(self) -> dict:
        """List all identity resolution rulesets."""
        return self._request('GET', '/identity-resolutions')

    def get_identity_ruleset(self, ruleset_name: str) -> dict:
        """Get details for a specific identity ruleset."""
        return self._request('GET', f'/identity-resolutions/{ruleset_name}')

    def run_identity_resolution(self, ruleset_name: str) -> dict:
        """Run identity resolution for a ruleset."""
        return self._request('POST', f'/identity-resolutions/{ruleset_name}/actions/run-now', json_data={})

    def lookup_unified_id(
        self,
        entity_name: str,
        data_source_id: str,
        data_source_object_id: str,
        source_record_id: str
    ) -> dict:
        """
        Look up a unified ID from a source record.

        Args:
            entity_name: Name of the entity (e.g., ssot__Individual__dlm)
            data_source_id: ID of the data source
            data_source_object_id: ID of the data source object
            source_record_id: ID of the source record
        """
        return self._request(
            'GET',
            f'/universalIdLookup/{entity_name}/{data_source_id}/{data_source_object_id}/{source_record_id}',
        )

    # Additional identity resolution endpoints
    def create_identity_ruleset(self, ruleset_definition: dict) -> dict:
        """Create a new identity ruleset."""
        return self._request('POST', '/identity-resolutions', json_data=ruleset_definition)

    def update_identity_ruleset(self, ruleset_name: str, updates: dict) -> dict:
        """Update an identity ruleset."""
        return self._request('PATCH', f'/identity-resolutions/{ruleset_name}', json_data=updates)

    def delete_identity_ruleset(self, ruleset_name: str) -> dict:
        """Delete an identity ruleset."""
        return self._request('DELETE', f'/identity-resolutions/{ruleset_name}')
