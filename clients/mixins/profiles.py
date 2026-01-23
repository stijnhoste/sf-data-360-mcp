"""Profile Query API mixin for ConnectAPIClient."""

from typing import Optional


class ProfilesMixin:
    """Mixin providing profile query methods."""

    def get_profile_metadata(self) -> dict:
        """Get profile metadata."""
        return self._request("GET", "/profile/metadata")

    def get_profile_dmo_metadata(self, data_model_name: str) -> dict:
        """Get metadata for a specific data model (DMO) in profile metadata."""
        return self._request("GET", f"/profile/metadata/{data_model_name}")

    def query_profile(
        self,
        dmo_name: str,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> dict:
        """Query profile records from a DMO."""
        params = {}
        if limit:
            params['limit'] = limit
        if offset:
            params['offset'] = offset
        return self._request('GET', f'/profile/{dmo_name}', params=params or None)

    def get_profile_record(self, dmo_name: str, record_id: str) -> dict:
        """Get a specific profile record."""
        return self._request('GET', f'/profile/{dmo_name}/{record_id}')

    def get_profile_record_with_children(
        self,
        dmo_name: str,
        record_id: str,
        child_dmo_name: str
    ) -> dict:
        """Get a profile record with related child records."""
        return self._request('GET', f'/profile/{dmo_name}/{record_id}/{child_dmo_name}')

    def get_profile_record_with_insights(
        self,
        dmo_name: str,
        record_id: str,
        ci_name: str
    ) -> dict:
        """Get a profile record with calculated insight data."""
        return self._request('GET', f'/profile/{dmo_name}/{record_id}/calculated-insights/{ci_name}')
