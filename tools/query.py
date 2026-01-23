"""
SQL query tools - execute, validate, and format queries.
"""
from typing import Optional
from pydantic import Field

from clients import run_query
from clients.validation import validate_sql_syntax, validate_query_with_metadata, format_query

from .base import (
    mcp, ensure_session, get_session, get_connect_api,
    validate_identifier, DEFAULT_LIST_TABLE_FILTER, resolve_field_default, parse_json_param
)


@mcp.tool(description="Execute a SQL query against Data Cloud (PostgreSQL dialect)")
def query(
    sql: str = Field(description="SQL query. Always quote identifiers and use exact casing."),
) -> dict:
    """Execute a SQL query and return results."""
    ensure_session()
    return run_query(get_session(), sql)


@mcp.tool(description="List available tables in Data Cloud")
def list_tables() -> list[str]:
    """List tables matching the DEFAULT_LIST_TABLE_FILTER pattern."""
    ensure_session()
    validated_filter = validate_identifier(DEFAULT_LIST_TABLE_FILTER, "table filter")
    sql = f"""SELECT c.relname AS TABLE_NAME
              FROM pg_catalog.pg_namespace n, pg_catalog.pg_class c
              LEFT JOIN pg_catalog.pg_description d ON (c.oid = d.objoid AND d.objsubid = 0 AND d.classoid = 'pg_class'::regclass)
              WHERE c.relnamespace = n.oid AND c.relname LIKE '{validated_filter}'"""
    result = run_query(get_session(), sql)
    return [x[0] for x in result.get("data", [])]


@mcp.tool(description="Get column names for a table")
def describe_table(
    table: str = Field(description="The table name"),
) -> list[str]:
    """Returns list of column names for the specified table."""
    ensure_session()
    validated_table = validate_identifier(table, "table")
    sql = f"""SELECT a.attname FROM pg_catalog.pg_namespace n
              JOIN pg_catalog.pg_class c ON (c.relnamespace = n.oid)
              JOIN pg_catalog.pg_attribute a ON (a.attrelid = c.oid)
              WHERE a.attnum > 0 AND NOT a.attisdropped AND c.relname='{validated_table}'"""
    result = run_query(get_session(), sql)
    return [x[0] for x in result.get("data", [])]


@mcp.tool(description="Validate SQL query syntax before execution")
def validate_query(
    sql: str = Field(description="The SQL query to validate"),
    check_metadata: bool = Field(default=False, description="Also validate table/column names"),
) -> dict:
    """Validate SQL syntax and optionally check against metadata."""
    result = validate_sql_syntax(sql)

    if not result.get("valid") or not check_metadata:
        return result

    try:
        ensure_session()
        tables = list_tables()
        table_columns = {}
        metadata_result = get_connect_api().get_metadata()
        for entity in metadata_result.get('metadata', []):
            entity_name = entity.get('name', '')
            columns = [f.get('name', '') for f in entity.get('fields', [])]
            table_columns[entity_name] = columns
        return validate_query_with_metadata(sql, tables, table_columns)
    except Exception:
        return result


@mcp.tool(description="Format a SQL query for readability")
def format_sql(
    sql: str = Field(description="The SQL query to format"),
) -> str:
    """Format SQL query with proper indentation."""
    return format_query(sql)


@mcp.tool(description="Cancel a running SQL query")
def cancel_sql_query(
    query_id: str = Field(description="The query ID from query submission response"),
) -> dict:
    """Cancel a long-running SQL query."""
    ensure_session()
    return get_connect_api().cancel_sql_query(query_id)


@mcp.tool(description="Execute a query using the V2 API")
def query_v2(
    query_definition: str = Field(description="JSON query definition object"),
) -> dict:
    """Execute a query using the V2 query API format."""
    import json
    ensure_session()
    try:
        definition = json.loads(query_definition)
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON: {e}"}
    return get_connect_api().query_v2(definition)


@mcp.tool(description="Get next batch of V2 query results")
def get_query_batch_v2(
    batch_id: str = Field(description="The nextBatchId from a previous V2 query response"),
) -> dict:
    """Retrieve the next batch of results from a V2 query."""
    ensure_session()
    return get_connect_api().get_query_batch_v2(batch_id)


@mcp.tool(description="Execute a query using the V1 query endpoint")
def query_v1(
    query_definition: str = Field(description="JSON query definition object"),
    params: Optional[str] = Field(default=None, description="Optional JSON object of query params"),
) -> dict:
    """Execute a query using the V1 query API format."""
    import json
    ensure_session()
    try:
        definition = json.loads(query_definition)
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON in query_definition: {e}"}
    params_value = resolve_field_default(params)
    if params_value:
        try:
            params_obj = json.loads(params_value)
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON in params: {e}"}
    else:
        params_obj = None
    return get_connect_api().query_v1(definition, params=params_obj)


@mcp.tool(description="Create an SQL query (raw query-sql endpoint)")
def create_sql_query(
    sql: str = Field(description="SQL query string"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
    workload_name: Optional[str] = Field(default=None, description="Optional workload name for logging"),
    sql_parameters: Optional[str] = Field(default=None, description="Optional JSON object of sqlParameters"),
) -> dict:
    """Submit an SQL query request and retrieve the first chunk of data."""
    ensure_session()
    dataspace = resolve_field_default(dataspace)
    workload_name = resolve_field_default(workload_name)
    sql_parameters = resolve_field_default(sql_parameters)
    if sql_parameters:
        sql_params_obj = parse_json_param(sql_parameters, "sql_parameters")
    else:
        sql_params_obj = None
    return get_connect_api().create_sql_query(
        sql=sql,
        dataspace=dataspace,
        workload_name=workload_name,
        sql_parameters=sql_params_obj,
    )


@mcp.tool(description="Get SQL query status (raw query-sql endpoint)")
def get_sql_query(
    query_id: str = Field(description="SQL queryId"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
    wait_time_ms: Optional[int] = Field(default=None, description="Optional long-poll wait time in ms (max 10000)"),
    workload_name: Optional[str] = Field(default=None, description="Optional workload name for logging"),
) -> dict:
    """Get the status of a submitted SQL query."""
    ensure_session()
    return get_connect_api().get_sql_query(
        query_id=query_id,
        dataspace=resolve_field_default(dataspace),
        wait_time_ms=resolve_field_default(wait_time_ms),
        workload_name=resolve_field_default(workload_name),
    )


@mcp.tool(description="Get additional SQL query rows (raw query-sql endpoint)")
def get_sql_query_rows(
    query_id: str = Field(description="SQL queryId"),
    dataspace: Optional[str] = Field(default=None, description="Optional dataspace (default is 'default')"),
    row_limit: Optional[int] = Field(default=None, description="Maximum rows to return"),
    offset: Optional[int] = Field(default=None, description="Row offset"),
    omit_schema: Optional[bool] = Field(default=None, description="Whether to omit schema from the response"),
    workload_name: Optional[str] = Field(default=None, description="Optional workload name for logging"),
) -> dict:
    """Fetch additional rows for a submitted SQL query."""
    ensure_session()
    return get_connect_api().get_sql_query_rows(
        query_id=query_id,
        dataspace=resolve_field_default(dataspace),
        row_limit=resolve_field_default(row_limit),
        offset=resolve_field_default(offset),
        omit_schema=resolve_field_default(omit_schema),
        workload_name=resolve_field_default(workload_name),
    )
