"""Calculated Insights API mixin for ConnectAPIClient."""

from typing import Optional, List


class InsightsMixin:
    """Mixin providing calculated insights methods."""

    def list_calculated_insights(self) -> dict:
        """List all calculated insights."""
        return self._request('GET', '/calculated-insights')

    def get_calculated_insight(self, api_name: str) -> dict:
        """Get details for a specific calculated insight."""
        return self._request('GET', f'/calculated-insights/{api_name}')

    def query_calculated_insight(
        self,
        ci_name: str,
        dimensions: Optional[List[str]] = None,
        measures: Optional[List[str]] = None,
        filters: Optional[List[dict] | str] = None,
        order_by: Optional[str] = None,
        limit: Optional[int] = None
    ) -> dict:
        """
        Query a calculated insight with optional dimensions, measures, and filters.

        Args:
            ci_name: Name of the calculated insight
            dimensions: List of dimension field names
            measures: List of measure field names
            filters: List of filter objects
            order_by: Field to order by
            limit: Maximum number of records
        """
        params = {}
        if dimensions:
            params['dimensions'] = ','.join(dimensions)
        if measures:
            params['measures'] = ','.join(measures)
        if limit:
            params['batchSize'] = limit
        if order_by:
            params['orderby'] = order_by

        if isinstance(filters, list):
            parts: list[str] = []
            for item in filters:
                if not isinstance(item, dict) or not item:
                    continue
                if "field" in item and "value" in item:
                    parts.append(f"{item['field']}={item['value']}")
                elif len(item) == 1:
                    k, v = next(iter(item.items()))
                    parts.append(f"{k}={v}")
            if parts:
                params["filters"] = f"[{','.join(parts)}]"
        elif isinstance(filters, str) and filters:
            params["filters"] = filters

        return self._request('GET', f'/insight/calculated-insights/{ci_name}', params=params or None)

    def get_insight_metadata(self, ci_name: Optional[str] = None) -> dict:
        """Get metadata for insights (calculated insights, dimensions, measures)."""
        if ci_name:
            return self._request('GET', f'/insight/metadata/{ci_name}')
        return self._request('GET', '/insight/metadata')

    # Additional calculated insight endpoints
    def create_calculated_insight(self, ci_definition: dict) -> dict:
        """Create a new calculated insight."""
        return self._request('POST', '/calculated-insights', json_data=ci_definition)

    def update_calculated_insight(self, ci_name: str, updates: dict) -> dict:
        """Update a calculated insight."""
        return self._request('PATCH', f'/calculated-insights/{ci_name}', json_data=updates)

    def delete_calculated_insight(self, ci_name: str) -> dict:
        """Delete a calculated insight."""
        return self._request('DELETE', f'/calculated-insights/{ci_name}')

    def run_calculated_insight(self, ci_name: str) -> dict:
        """Run a calculated insight refresh."""
        return self._request('POST', f'/calculated-insights/{ci_name}/actions/run', json_data={})
