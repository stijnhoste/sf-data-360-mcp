"""
API Clients for Salesforce Data Cloud Connect API.

This package provides domain-specific client modules that wrap the
/services/data/v65.0/ssot/* endpoints.
"""

from .base import BaseClient, DataCloudAPIError
from .client import ConnectAPIClient
from .sql import run_query
from .auth import SFCLIAuth, sf_cli
from .validation import validate_sql_syntax, validate_query_with_metadata, format_query

__all__ = [
    'BaseClient',
    'DataCloudAPIError',
    'ConnectAPIClient',
    'run_query',
    'SFCLIAuth',
    'sf_cli',
    'validate_sql_syntax',
    'validate_query_with_metadata',
    'format_query',
]
