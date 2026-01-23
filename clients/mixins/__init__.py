"""
Domain-specific mixins for ConnectAPIClient.

Each mixin provides methods for a specific API domain, keeping the
ConnectAPIClient class manageable while maintaining backward compatibility.
"""

from .segments import SegmentsMixin
from .activations import ActivationsMixin
from .streams import StreamsMixin
from .transforms import TransformsMixin
from .connections import ConnectionsMixin
from .dlo_dmo import DLODMOMixin
from .dataspaces import DataSpacesMixin
from .ml import MLMixin
from .insights import InsightsMixin
from .identity import IdentityMixin
from .graphs import GraphsMixin
from .profiles import ProfilesMixin
from .admin import AdminMixin
from .clean_room import CleanRoomMixin

__all__ = [
    'SegmentsMixin',
    'ActivationsMixin',
    'StreamsMixin',
    'TransformsMixin',
    'ConnectionsMixin',
    'DLODMOMixin',
    'DataSpacesMixin',
    'MLMixin',
    'InsightsMixin',
    'IdentityMixin',
    'GraphsMixin',
    'ProfilesMixin',
    'AdminMixin',
    'CleanRoomMixin',
]
