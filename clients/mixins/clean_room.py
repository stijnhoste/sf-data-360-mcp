"""Data Clean Room API mixin for ConnectAPIClient."""

from typing import Optional


class CleanRoomMixin:
    """Mixin providing Data Clean Room methods."""

    # Collaborations
    def list_data_clean_room_collaborations(self, params: Optional[dict] = None) -> dict:
        """Get a list of data clean room collaborations."""
        return self._request("GET", "/data-clean-room/collaborations", params=params or None)

    def create_data_clean_room_collaboration(self, collaboration_definition: dict) -> dict:
        """Create a new data clean room collaboration."""
        return self._request(
            "POST",
            "/data-clean-room/collaborations",
            json_data=collaboration_definition,
        )

    def accept_data_clean_room_collaboration_invitation(self, collaboration_id_or_api_name: str, payload: dict) -> dict:
        """Accept an invitation for a data clean room collaboration."""
        return self._request(
            "POST",
            f"/data-clean-room/collaborations/{collaboration_id_or_api_name}/actions/accept-invitation",
            json_data=payload,
        )

    def reject_data_clean_room_collaboration_invitation(self, collaboration_id_or_api_name: str, payload: dict) -> dict:
        """Reject an invitation for a data clean room collaboration."""
        return self._request(
            "POST",
            f"/data-clean-room/collaborations/{collaboration_id_or_api_name}/actions/reject-invitation",
            json_data=payload,
        )

    def run_data_clean_room_collaboration(self, collaboration_id_or_api_name: str, payload: dict) -> dict:
        """Run a data clean room collaboration."""
        return self._request(
            "POST",
            f"/data-clean-room/collaborations/{collaboration_id_or_api_name}/actions/run",
            json_data=payload,
        )

    def list_data_clean_room_collaboration_jobs(self, collaboration_id_or_api_name: str, params: Optional[dict] = None) -> dict:
        """Get jobs for a data clean room collaboration."""
        return self._request(
            "GET",
            f"/data-clean-room/collaborations/{collaboration_id_or_api_name}/jobs",
            params=params or None,
        )

    # Providers
    def list_data_clean_room_providers(self, params: Optional[dict] = None) -> dict:
        """Get a list of data clean room providers."""
        return self._request("GET", "/data-clean-room/providers", params=params or None)

    def get_data_clean_room_provider(self, provider_id_or_api_name: str) -> dict:
        """Get a data clean room provider."""
        return self._request("GET", f"/data-clean-room/providers/{provider_id_or_api_name}")

    def create_data_clean_room_provider(self, provider_definition: dict) -> dict:
        """Create a new data clean room provider."""
        return self._request("POST", "/data-clean-room/providers", json_data=provider_definition)

    def list_data_clean_room_provider_templates(self, provider_id_or_api_name: str, params: Optional[dict] = None) -> dict:
        """Get a list of templates available for a provider."""
        return self._request(
            "GET",
            f"/data-clean-room/providers/{provider_id_or_api_name}/templates",
            params=params or None,
        )

    # Templates
    def list_data_clean_room_templates(self, params: Optional[dict] = None) -> dict:
        """Get a list of data clean room templates."""
        return self._request("GET", "/data-clean-room/templates", params=params or None)

    # Specifications
    def list_data_clean_room_specifications(self, params: Optional[dict] = None) -> dict:
        """Get a list of data clean room specifications."""
        return self._request("GET", "/data-clean-room/specifications", params=params or None)

    def create_data_clean_room_specification(self, specification_definition: dict) -> dict:
        """Create a new data clean room specification."""
        return self._request(
            "POST",
            "/data-clean-room/specifications",
            json_data=specification_definition,
        )

    # Additional collaboration endpoints
    def get_data_clean_room_collaboration(self, collaboration_id_or_api_name: str) -> dict:
        """Get a specific data clean room collaboration."""
        return self._request("GET", f"/data-clean-room/collaborations/{collaboration_id_or_api_name}")

    def update_data_clean_room_collaboration(self, collaboration_id_or_api_name: str, updates: dict) -> dict:
        """Update a data clean room collaboration."""
        return self._request(
            "PATCH",
            f"/data-clean-room/collaborations/{collaboration_id_or_api_name}",
            json_data=updates,
        )

    def delete_data_clean_room_collaboration(self, collaboration_id_or_api_name: str) -> dict:
        """Delete a data clean room collaboration."""
        return self._request("DELETE", f"/data-clean-room/collaborations/{collaboration_id_or_api_name}")

    def get_data_clean_room_query_job(self, collaboration_id_or_api_name: str, job_id: str) -> dict:
        """Get a specific query job for a data clean room collaboration."""
        return self._request(
            "GET",
            f"/data-clean-room/collaborations/{collaboration_id_or_api_name}/jobs/{job_id}",
        )

    # Additional provider endpoints
    def update_data_clean_room_provider(self, provider_id_or_api_name: str, updates: dict) -> dict:
        """Update a data clean room provider."""
        return self._request(
            "PATCH",
            f"/data-clean-room/providers/{provider_id_or_api_name}",
            json_data=updates,
        )

    def delete_data_clean_room_provider(self, provider_id_or_api_name: str) -> dict:
        """Delete a data clean room provider."""
        return self._request("DELETE", f"/data-clean-room/providers/{provider_id_or_api_name}")

