"""Tests for SegmentsMixin and segment operations."""

import pytest
from unittest.mock import Mock, patch

from clients import ConnectAPIClient
from clients.base import DataCloudAPIError


class TestSegmentsMixin:
    """Tests for segment operations."""

    @pytest.fixture
    def client(self, mock_oauth_session):
        """Create a ConnectAPIClient with mocked session."""
        return ConnectAPIClient(mock_oauth_session)

    def test_list_segments_success(self, client, mock_response, sample_segments_response):
        """Test successful list_segments call."""
        response = mock_response(200, sample_segments_response)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.list_segments()

        assert result == sample_segments_response
        assert len(result['segments']) == 1
        mock_req.assert_called_once()
        assert mock_req.call_args[1]['method'] == 'GET'
        assert '/segments' in mock_req.call_args[1]['url']

    def test_get_segment_success(self, client, mock_response, sample_segment):
        """Test successful get_segment call."""
        response = mock_response(200, sample_segment)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.get_segment('Test_Segment')

        assert result == sample_segment
        assert '/segments/Test_Segment' in mock_req.call_args[1]['url']

    def test_get_segment_not_found(self, client, mock_response):
        """Test get_segment with non-existent segment."""
        response = mock_response(404, None, "Not Found", "Not Found")

        with patch.object(client._session, 'request', return_value=response):
            with pytest.raises(DataCloudAPIError) as exc_info:
                client.get_segment('NonExistent')

        assert exc_info.value.status_code == 404

    def test_get_segment_members_with_pagination(self, client, mock_response):
        """Test get_segment_members with limit and offset."""
        members_data = {
            "members": [{"id": "1"}, {"id": "2"}],
            "totalSize": 100
        }
        response = mock_response(200, members_data)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.get_segment_members('Test_Segment', limit=10, offset=20)

        assert result == members_data
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['params']['limit'] == 10
        assert call_kwargs['params']['offset'] == 20

    def test_get_segment_members_no_pagination(self, client, mock_response):
        """Test get_segment_members without pagination params."""
        members_data = {"members": []}
        response = mock_response(200, members_data)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            client.get_segment_members('Test_Segment')

        # params should be None when no pagination
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['params'] is None

    def test_count_segment(self, client, mock_response):
        """Test count_segment call."""
        count_data = {"count": 500}
        response = mock_response(200, count_data)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.count_segment('Test_Segment')

        assert result == count_data
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['method'] == 'POST'
        assert '/actions/count' in call_kwargs['url']

    def test_create_segment(self, client, mock_response):
        """Test create_segment call."""
        segment_def = {
            "apiName": "New_Segment",
            "displayName": "New Segment",
            "segmentOnApiName": "UnifiedIndividual__dlm"
        }
        created_segment = {**segment_def, "segmentStatus": "DRAFT"}
        response = mock_response(201, created_segment)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.create_segment(segment_def)

        assert result == created_segment
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['method'] == 'POST'
        assert call_kwargs['json'] == segment_def

    def test_update_segment(self, client, mock_response):
        """Test update_segment call."""
        updates = {"displayName": "Updated Name"}
        updated_segment = {"apiName": "Test_Segment", "displayName": "Updated Name"}
        response = mock_response(200, updated_segment)

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.update_segment('Test_Segment', updates)

        assert result == updated_segment
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['method'] == 'PATCH'
        assert call_kwargs['json'] == updates

    def test_delete_segment(self, client, mock_response):
        """Test delete_segment call."""
        response = mock_response(204, None, "")

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.delete_segment('Test_Segment')

        assert result == {"success": True}
        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['method'] == 'DELETE'

    def test_publish_segment(self, client, mock_response):
        """Test publish_segment call."""
        response = mock_response(200, {"status": "PUBLISHING"})

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.publish_segment('Test_Segment')

        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['method'] == 'POST'
        assert '/actions/publish' in call_kwargs['url']

    def test_deactivate_segment(self, client, mock_response):
        """Test deactivate_segment call."""
        response = mock_response(200, {"status": "DEACTIVATED"})

        with patch.object(client._session, 'request', return_value=response) as mock_req:
            result = client.deactivate_segment('Test_Segment')

        call_kwargs = mock_req.call_args[1]
        assert call_kwargs['method'] == 'POST'
        assert '/actions/deactivate' in call_kwargs['url']
