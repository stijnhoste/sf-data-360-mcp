"""Data Graphs API mixin for ConnectAPIClient."""

class GraphsMixin:
    """Mixin providing data graph methods."""

    def list_data_graphs(self) -> dict:
        """List all data graph metadata."""
        return self.get_data_graph_metadata()

    def get_data_graph_metadata(self) -> dict:
        """Get all data graph metadata."""
        return self._request("GET", "/data-graphs/metadata")

    def get_data_graph(self, graph_name: str) -> dict:
        """Get details for a specific data graph."""
        return self._request("GET", f"/data-graphs/{graph_name}")

    def query_data_graph_by_lookup(self, graph_entity_name: str, lookup_keys: dict | str) -> dict:
        """
        Fetch data from a data graph by lookup keys.

        The Connect API expects a single query parameter `lookupKeys` in the format:
        `[Field__c=value,OtherField__c=value]`.
        """
        if isinstance(lookup_keys, dict):
            pairs = [f"{k}={v}" for k, v in lookup_keys.items()]
            lookup_keys_value = f"[{','.join(pairs)}]"
        else:
            lookup_keys_value = lookup_keys

        return self._request(
            "GET",
            f"/data-graphs/data/{graph_entity_name}",
            params={"lookupKeys": lookup_keys_value},
        )

    def query_data_graph_by_id(self, graph_entity_name: str, record_id: str, params: dict | None = None) -> dict:
        """Fetch data from a data graph by record ID."""
        return self._request("GET", f"/data-graphs/data/{graph_entity_name}/{record_id}", params=params or None)

    # Additional data graph endpoints
    def create_data_graph(self, graph_definition: dict) -> dict:
        """Create a new data graph."""
        return self._request("POST", "/data-graphs", json_data=graph_definition)

    def delete_data_graph(self, graph_name: str) -> dict:
        """Delete a data graph."""
        return self._request("DELETE", f"/data-graphs/{graph_name}")

    def refresh_data_graph(self, graph_name: str) -> dict:
        """Refresh a data graph."""
        return self._request("POST", f"/data-graphs/{graph_name}/actions/refresh", json_data={})
