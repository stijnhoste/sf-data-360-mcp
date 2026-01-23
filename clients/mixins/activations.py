"""Activations API mixin for ConnectAPIClient."""

from typing import Optional


class ActivationsMixin:
    """Mixin providing activation management methods."""

    def list_activations(self) -> dict:
        """List all activations."""
        return self._request("GET", "/activations")

    def get_activation(self, activation_id: str) -> dict:
        """Get details for a specific activation."""
        return self._request("GET", f"/activations/{activation_id}")

    def get_audience_records(
        self,
        activation_id: str,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> dict:
        """Get audience DMO records for an activation."""
        params = {}
        if limit:
            params['limit'] = limit
        if offset:
            params['offset'] = offset
        return self._request("GET", f"/activations/{activation_id}/data", params=params or None)

    def list_activation_targets(self) -> dict:
        """List all available activation targets."""
        return self._request("GET", "/activation-targets")

    # Additional activation target endpoints
    def get_activation_target(self, target_api_name: str) -> dict:
        """Get details for a specific activation target."""
        return self._request("GET", f"/activation-targets/{target_api_name}")

    def create_activation_target(self, target_definition: dict) -> dict:
        """Create a new activation target."""
        return self._request("POST", "/activation-targets", json_data=target_definition)

    def update_activation_target(self, target_api_name: str, updates: dict) -> dict:
        """Update an activation target."""
        return self._request("PATCH", f"/activation-targets/{target_api_name}", json_data=updates)

    # Additional activation endpoints
    def create_activation(self, activation_definition: dict) -> dict:
        """Create a new activation."""
        return self._request("POST", "/activations", json_data=activation_definition)

    def update_activation(self, activation_id: str, updates: dict) -> dict:
        """Update an activation."""
        return self._request("PUT", f"/activations/{activation_id}", json_data=updates)

    def delete_activation(self, activation_id: str) -> dict:
        """Delete an activation."""
        return self._request("DELETE", f"/activations/{activation_id}")

    def list_activation_external_platforms(self) -> dict:
        """Get a paginated list of activation external platforms."""
        return self._request("GET", "/activation-external-platforms")
