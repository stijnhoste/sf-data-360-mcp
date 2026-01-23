"""Data Streams API mixin for ConnectAPIClient."""


class StreamsMixin:
    """Mixin providing data stream management methods."""

    def list_data_streams(self) -> dict:
        """List all data streams."""
        return self._request('GET', '/data-streams')

    def get_data_stream(self, stream_name: str) -> dict:
        """Get details for a specific data stream."""
        return self._request('GET', f'/data-streams/{stream_name}')

    def run_data_stream(self, record_id_or_developer_name: str, interactive: bool | None = None) -> dict:
        """
        Run a data stream.

        Args:
            record_id_or_developer_name: Data stream record ID or developer name.
            interactive: Whether to execute fast forward conversion (supported only for some connector types).
        """
        params = {"interactive": interactive} if interactive is not None else None
        return self._request(
            "POST",
            f"/data-streams/{record_id_or_developer_name}/actions/run",
            params=params,
            json_data={},
        )

    # Additional data stream endpoints
    def create_data_stream(self, stream_definition: dict) -> dict:
        """Create a new data stream."""
        return self._request('POST', '/data-streams', json_data=stream_definition)

    def update_data_stream(self, stream_name: str, updates: dict) -> dict:
        """Update a data stream."""
        return self._request('PATCH', f'/data-streams/{stream_name}', json_data=updates)

    def delete_data_stream(self, stream_name: str) -> dict:
        """Delete a data stream."""
        return self._request('DELETE', f'/data-streams/{stream_name}')
