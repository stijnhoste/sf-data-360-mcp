"""
Raw Connect API tool.

This module exposes a single generic MCP tool that can call any documented
Data Cloud Connect API endpoint under `/ssot/*`. This ensures the MCP surface
area can cover the full Connect API spec even when a dedicated wrapper tool
doesn't exist yet.
"""

from typing import Optional

from pydantic import Field

from .base import mcp, ensure_session, get_connect_api, parse_json_param, resolve_field_default


@mcp.tool(description="Call any Data Cloud Connect API endpoint under /ssot/* (raw request)")
def connect_api_request(
    method: str = Field(description="HTTP method: GET, POST, PUT, PATCH, DELETE"),
    path: str = Field(description="Endpoint path under /ssot, e.g. /connections/{id}/schema"),
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
    body: Optional[str] = Field(default=None, description="Optional JSON object request body"),
) -> dict:
    """
    Make a raw request to the Connect API (ssot) endpoints.

    Notes:
    - `path` must be a relative path under `/ssot/*` (no full URLs).
    - `params` and `body` are JSON strings and must parse to JSON objects.
    """
    ensure_session()

    method = (method or "").upper().strip()
    if method not in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
        return {"error": f"Unsupported method: {method}"}

    path = (path or "").strip()
    if not path:
        return {"error": "path is required"}
    if "://" in path:
        return {"error": "path must be a relative /ssot path, not a full URL"}
    if ".." in path:
        return {"error": "path must not contain '..'"}
    if not path.startswith("/"):
        path = "/" + path

    params_value = resolve_field_default(params)
    body_value = resolve_field_default(body)

    params_obj = parse_json_param(params_value, "params") if params_value else None
    body_obj = parse_json_param(body_value, "body") if body_value else None

    return get_connect_api()._request(method, path, params=params_obj or None, json_data=body_obj)

