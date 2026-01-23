"""Admin, Limits, and Infrastructure API mixin for ConnectAPIClient."""

from typing import Optional

from ..base import API_VERSION, DataCloudAPIError, _rate_limiter


class AdminMixin:
    """Mixin providing admin, limits, and infrastructure methods."""

    # Limits
    def get_limits(self) -> dict:
        """
        Get API limits and usage for the org.

        Note: Uses /services/data/vXX.0/limits, not the /ssot base path.
        """
        instance_url = self.oauth_session.get_instance_url()
        url = f"{instance_url}/services/data/{API_VERSION}/limits"
        headers = {
            "Authorization": f"Bearer {self.oauth_session.get_token()}",
            "Content-Type": "application/json",
        }

        # Use the retry-enabled session and apply rate limiting
        _rate_limiter.wait_if_needed()
        response = self._session.get(url, headers=headers, timeout=120)

        if response.status_code >= 400:
            raise DataCloudAPIError(response.status_code, response.reason, response.text)
        return response.json()

    # Data Actions
    def list_data_actions(self) -> dict:
        """List all data actions."""
        return self._request('GET', '/data-actions')

    def list_data_action_targets(self) -> dict:
        """List all data action targets."""
        return self._request('GET', '/data-action-targets')

    def create_data_action(self, action_definition: dict) -> dict:
        """Create a new data action."""
        return self._request('POST', '/data-actions', json_data=action_definition)

    def create_data_action_target(self, target_definition: dict) -> dict:
        """Create a new data action target."""
        return self._request('POST', '/data-action-targets', json_data=target_definition)

    def get_data_action(self, api_name: str) -> dict:
        """Get a specific data action."""
        return self._request('GET', f'/data-actions/{api_name}')

    def update_data_action(self, api_name: str, updates: dict) -> dict:
        """Update a data action."""
        return self._request('PATCH', f'/data-actions/{api_name}', json_data=updates)

    def delete_data_action(self, api_name: str) -> dict:
        """Delete a data action."""
        return self._request('DELETE', f'/data-actions/{api_name}')

    def get_data_action_target(self, api_name: str) -> dict:
        """Get a specific data action target."""
        return self._request('GET', f'/data-action-targets/{api_name}')

    def delete_data_action_target(self, api_name: str) -> dict:
        """Delete a data action target."""
        return self._request('DELETE', f'/data-action-targets/{api_name}')

    def get_data_action_target_signing_key(self, api_name: str) -> dict:
        """Generate a signing key for a data action target."""
        return self._request('POST', f'/data-action-targets/{api_name}/signing-key', json_data={})

    # Private Network Routes
    def list_private_network_routes(self) -> dict:
        """List all private network routes."""
        return self._request('GET', '/private-network-routes')

    def get_private_network_route(self, route_id: str) -> dict:
        """Get a specific private network route."""
        return self._request('GET', f'/private-network-routes/{route_id}')

    def create_private_network_route(self, route_definition: dict) -> dict:
        """Create a new private network route."""
        return self._request('POST', '/private-network-routes', json_data=route_definition)

    def delete_private_network_route(self, route_id: str) -> dict:
        """Delete a private network route."""
        return self._request('DELETE', f'/private-network-routes/{route_id}')

    # Data Kits
    def undeploy_data_kit_component(
        self,
        data_kit_name: str,
        undeploy_definition: dict,
        async_mode: bool = True,
        dataspace: str | None = None,
    ) -> dict:
        """Undeploy components previously deployed from a data kit."""
        params: dict = {"asyncMode": async_mode}
        if dataspace:
            params["dataspace"] = dataspace
        return self._request(
            'POST',
            f'/data-kits/{data_kit_name}/undeploy',
            params=params,
            json_data=undeploy_definition,
        )

    def get_data_kit_component_dependencies(
        self,
        data_kit_name: str,
        component_name: str,
        component_type: str,
        dataspace: str | None = None,
    ) -> dict:
        """Get dependencies for a data kit component."""
        params: dict = {"componentType": component_type}
        if dataspace:
            params["dataspace"] = dataspace
        return self._request(
            'GET',
            f'/data-kits/{data_kit_name}/components/{component_name}/dependencies',
            params=params,
        )

    def get_data_kit_deployment_status(
        self,
        data_kit_name: str,
        component_name: str,
        component_type: str,
        dataspace: str | None = None,
    ) -> dict:
        """Get deployment status for a specific data kit component."""
        params: dict = {"componentType": component_type}
        if dataspace:
            params["dataspace"] = dataspace
        return self._request(
            'GET',
            f'/data-kits/{data_kit_name}/components/{component_name}/deployment-status',
            params=params,
        )

    # Metadata
    def get_metadata(
        self,
        entity_name: Optional[str] = None,
        entity_type: Optional[str] = None,
        entity_category: Optional[str] = None
    ) -> dict:
        """Get metadata for Data Cloud entities."""
        params = {}
        if entity_name:
            params['entityName'] = entity_name
        if entity_type:
            params['entityType'] = entity_type
        if entity_category:
            params['entityCategory'] = entity_category
        return self._request('GET', '/metadata', params=params or None)
