"""Data Spaces API mixin for ConnectAPIClient."""


class DataSpacesMixin:
    """Mixin providing data space management methods."""

    def list_data_spaces(self) -> dict:
        """List all data spaces."""
        return self._request('GET', '/data-spaces')

    def get_data_space(self, space_name: str) -> dict:
        """Get details for a specific data space."""
        return self._request('GET', f'/data-spaces/{space_name}')

    def get_data_space_members(self, space_name: str) -> dict:
        """Get members (objects) in a data space."""
        return self._request('GET', f'/data-spaces/{space_name}/members')

    def create_data_space(self, space_definition: dict) -> dict:
        """Create a new data space."""
        return self._request('POST', '/data-spaces', json_data=space_definition)

    def update_data_space(self, space_name: str, updates: dict) -> dict:
        """Update a data space."""
        return self._request('PATCH', f'/data-spaces/{space_name}', json_data=updates)

    def update_data_space_members(self, space_name: str, members: dict) -> dict:
        """Update members in a data space."""
        return self._request('PUT', f'/data-spaces/{space_name}/members', json_data=members)

    def get_data_space_member(self, space_name: str, member_name: str) -> dict:
        """Get a specific member from a data space."""
        return self._request('GET', f'/data-spaces/{space_name}/members/{member_name}')
