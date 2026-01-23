"""Data Transforms API mixin for ConnectAPIClient."""


class TransformsMixin:
    """Mixin providing data transform management methods."""

    def list_data_transforms(self) -> dict:
        """List all data transforms."""
        return self._request('GET', '/data-transforms')

    def get_data_transform(self, transform_name: str) -> dict:
        """Get details for a specific data transform."""
        return self._request('GET', f'/data-transforms/{transform_name}')

    def get_transform_run_history(self, transform_name: str) -> dict:
        """Get run history for a data transform."""
        return self._request('GET', f'/data-transforms/{transform_name}/run-history')

    def run_data_transform(self, transform_name: str) -> dict:
        """Run a data transform."""
        return self._request('POST', f'/data-transforms/{transform_name}/actions/run', json_data={})

    # Additional data transform endpoints
    def create_data_transform(self, transform_definition: dict) -> dict:
        """Create a new data transform."""
        return self._request('POST', '/data-transforms', json_data=transform_definition)

    def update_data_transform(self, transform_name: str, updates: dict) -> dict:
        """Update a data transform."""
        return self._request('PUT', f'/data-transforms/{transform_name}', json_data=updates)

    def delete_data_transform(self, transform_name: str) -> dict:
        """Delete a data transform."""
        return self._request('DELETE', f'/data-transforms/{transform_name}')

    def cancel_data_transform(self, transform_name: str) -> dict:
        """Cancel a running data transform."""
        return self._request('POST', f'/data-transforms/{transform_name}/actions/cancel', json_data={})

    def retry_data_transform(self, transform_name: str) -> dict:
        """Retry a data transform."""
        return self._request('POST', f'/data-transforms/{transform_name}/actions/retry', json_data={})

    def refresh_data_transform_status(self, transform_name: str) -> dict:
        """Refresh the status of a data transform."""
        return self._request('POST', f'/data-transforms/{transform_name}/actions/refresh-status', json_data={})

    def get_transform_schedule(self, transform_name: str) -> dict:
        """Get the schedule for a transform."""
        return self._request('GET', f'/data-transforms/{transform_name}/schedule')

    def update_transform_schedule(self, transform_name: str, schedule: dict) -> dict:
        """Update the schedule for a transform."""
        return self._request('PUT', f'/data-transforms/{transform_name}/schedule', json_data=schedule)

    def validate_data_transform(self, transform_definition: dict) -> dict:
        """Validate a transform definition without creating it."""
        return self._request('POST', '/data-transforms-validation', json_data=transform_definition)
