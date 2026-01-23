"""Segments API mixin for ConnectAPIClient."""

from typing import Optional


class SegmentsMixin:
    """Mixin providing segment management methods."""

    def list_segments(self) -> dict:
        """
        List all segments.

        Returns:
            dict: List of segment metadata
        """
        return self._request('GET', '/segments')

    def get_segment(self, segment_name: str) -> dict:
        """
        Get details for a specific segment.

        Args:
            segment_name: Name of the segment

        Returns:
            dict: Segment details
        """
        return self._request('GET', f'/segments/{segment_name}')

    def get_segment_members(
        self,
        segment_name: str,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> dict:
        """
        Get members of a segment.

        Args:
            segment_name: Name of the segment
            limit: Maximum number of members to return
            offset: Offset for pagination

        Returns:
            dict: Segment members
        """
        params = {}
        if limit:
            params['limit'] = limit
        if offset:
            params['offset'] = offset

        return self._request('GET', f'/segments/{segment_name}/members', params=params or None)

    def count_segment(self, segment_name: str) -> dict:
        """
        Get the count of members in a segment.

        Args:
            segment_name: Name of the segment

        Returns:
            dict: Segment count result
        """
        return self._request('POST', f'/segments/{segment_name}/actions/count', json_data={})

    def create_segment(self, segment_definition: dict) -> dict:
        """
        Create a new segment.

        Args:
            segment_definition: Segment configuration

        Returns:
            dict: Created segment details
        """
        return self._request('POST', '/segments', json_data=segment_definition)

    def update_segment(self, segment_name: str, segment_updates: dict) -> dict:
        """
        Update an existing segment.

        Args:
            segment_name: Name of the segment to update
            segment_updates: Fields to update

        Returns:
            dict: Updated segment details
        """
        return self._request('PATCH', f'/segments/{segment_name}', json_data=segment_updates)

    def delete_segment(self, segment_name: str) -> dict:
        """
        Delete a segment.

        Args:
            segment_name: Name of the segment to delete

        Returns:
            dict: Deletion result
        """
        return self._request('DELETE', f'/segments/{segment_name}')

    def publish_segment(self, segment_name: str) -> dict:
        """
        Publish a segment to make it available for activation.

        Args:
            segment_name: Name of the segment to publish

        Returns:
            dict: Publish result
        """
        return self._request('POST', f'/segments/{segment_name}/actions/publish', json_data={})

    def deactivate_segment(self, segment_name: str) -> dict:
        """
        Deactivate a published segment.

        Args:
            segment_name: Name of the segment to deactivate

        Returns:
            dict: Deactivation result
        """
        return self._request('POST', f'/segments/{segment_name}/actions/deactivate', json_data={})
