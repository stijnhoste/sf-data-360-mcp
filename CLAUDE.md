# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

MCP server connecting AI assistants (Cursor, Claude Code) to Salesforce Data Cloud. Provides comprehensive Data Cloud integration with 204 tools and full Connect API coverage.

| Feature | Description |
|---------|-------------|
| **Tools** | 204 tools |
| **Auth** | SF CLI (no setup required) |
| **APIs** | Full Connect API coverage |

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Authenticate with SF CLI
sf org login web --alias my-dc-org

# Run the MCP server (typically launched by Cursor/Claude Code, not manually)
python server.py

# Test the query API directly
python -m clients.sql
```

## Architecture

```
server.py                      # Thin entry point - imports tools package and runs MCP
├── tools/                     # Domain-specific tool modules (auto-registered)
│   ├── __init__.py            # Imports all modules to register tools with mcp
│   ├── base.py                # Shared mcp instance, session management, helpers
│   ├── org.py                 # Org management (list_orgs, set_target_org)
│   ├── query.py               # SQL query tools (query, list_tables, describe_table)
│   ├── metadata.py            # Metadata discovery (describe_table_full, get_relationships)
│   ├── segments.py            # Segment CRUD operations
│   ├── activations.py         # Activation and target management
│   ├── streams.py             # Data stream operations
│   ├── transforms.py          # Data transform operations
│   ├── connections.py         # Connection and connector management
│   ├── dlo_dmo.py             # DLO and DMO operations
│   ├── dataspaces.py          # Data space management
│   ├── insights.py            # Calculated insights
│   ├── graphs.py              # Data graph operations
│   ├── identity.py            # Identity resolution
│   ├── ml.py                  # ML models, Document AI, semantic search
│   ├── admin.py               # Admin, limits, data actions, network routes
│   └── profile.py             # Profile query tools
└── clients/                   # API client implementations
    ├── __init__.py            # Package init and exports
    ├── base.py                # Base HTTP client with request handling
    ├── client.py              # Full ConnectAPIClient with all API methods
    ├── sql.py                 # SQL query client (run_query)
    ├── auth.py                # SF CLI org discovery and authentication
    └── validation.py          # SQL validation with sqlparse
```

### API Architecture

All tools use the Connect API which works with SF CLI authentication:

```
Connect API (/services/data/v65.0/ssot/*)
├── query-sql/*              → query()
├── metadata                 → get_metadata(), describe_table_full()
│
├── segments/*               → list_segments(), get_segment(), etc.
├── activations/*            → list_activations(), get_activation(), etc.
│
├── data-streams/*           → list_data_streams(), get_data_stream()
├── data-transforms/*        → list_data_transforms(), run_data_transform()
├── connections/*            → list_connections(), get_connection()
│
├── data-lake-objects/*      → list_data_lake_objects(), get_data_lake_object()
├── data-model-objects/*     → list_data_model_objects(), get_data_model_object()
├── data-spaces/*            → list_data_spaces(), get_data_space_members()
│
├── calculated-insights/*    → list_calculated_insights(), query_calculated_insight()
├── data-graphs/*            → list_data_graphs(), query_data_graph()
├── identity-resolutions/*   → list_identity_rulesets(), get_identity_ruleset()
├── universalIdLookup/*      → lookup_unified_id()
│
├── machine-learning/*       → list_ml_models(), get_prediction()
├── document-processing/*    → list_document_ai_configs()
├── search-index/*           → list_semantic_searches()
│
├── data-actions/*           → list_data_actions()
├── data-action-targets/*    → list_data_action_targets()
│
└── /services/data/v65.0/limits → get_limits()
```

See `api-reference/API_REFERENCE.md` for detailed endpoint documentation.

### Key Flows

**Authentication (clients/auth.py)**:
- Uses SF CLI's secure token storage (`sf org display`)
- No client secrets or Connected App setup required
- Multi-org support via `list_orgs()`, `set_target_org(alias)`
- Environment variable `DC_DEFAULT_ORG` for default org

**Query Execution (clients/sql.py)**:
- Submits SQL to `/services/data/v65.0/ssot/query-sql`
- Polls for completion using long-polling (`waitTimeMs=10000`)
- Paginates through results
- Returns `{data: [], metadata: []}`

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DC_DEFAULT_ORG` | No | - | SF CLI org alias to use by default |
| `DC_API_VERSION` | No | `v65.0` | Salesforce API version for Connect API |
| `DC_RETRY_TOTAL` | No | `3` | Number of retries for transient failures (5xx) |
| `DC_RETRY_BACKOFF` | No | `0.5` | Backoff factor between retries (seconds) |
| `DC_RATE_LIMIT_REQUESTS` | No | `100` | Max requests per rate limit window |
| `DC_RATE_LIMIT_WINDOW` | No | `20` | Rate limit window in seconds |
| `DEFAULT_LIST_TABLE_FILTER` | No | `%` | SQL LIKE pattern for filtering tables |

## MCP Tools (204 total)

### Org Management
| Tool | Description |
|------|-------------|
| `list_orgs()` | List all SF CLI authenticated orgs |
| `set_target_org(alias)` | Switch to a different org |
| `get_target_org()` | Get currently selected org |

### Query & SQL
| Tool | Description |
|------|-------------|
| `query(sql)` | Execute PostgreSQL-dialect SQL against Data Cloud |
| `validate_query(sql)` | Validate SQL syntax before execution |
| `format_sql(sql)` | Format SQL for readability |

### Schema Discovery
| Tool | Description |
|------|-------------|
| `list_tables()` | List tables matching `DEFAULT_LIST_TABLE_FILTER` |
| `describe_table(table)` | Get column names for a table |
| `describe_table_full(table)` | Get detailed schema with field types |
| `get_metadata(entity_name, entity_type, entity_category)` | Get rich metadata |
| `get_relationships(entity_name)` | Get entity relationships for JOINs |
| `explore_table(table, sample_size)` | Schema + samples + column profiles |
| `search_tables(keyword)` | Search tables/columns by keyword |

### Segments
| Tool | Description |
|------|-------------|
| `list_segments()` | List all segments |
| `get_segment(segment_name)` | Get segment details |
| `get_segment_members(segment_name, limit, offset)` | Get segment members |
| `count_segment(segment_name)` | Count segment members |
| `create_segment(segment_definition)` | Create a new segment |
| `update_segment(segment_name, updates)` | Update segment |
| `delete_segment(segment_name)` | Delete segment |
| `publish_segment(segment_name)` | Publish segment for activation |
| `deactivate_segment(segment_name)` | Deactivate a segment |

### Activations
| Tool | Description |
|------|-------------|
| `list_activations()` | List all activations |
| `get_activation(activation_id)` | Get activation details |
| `create_activation(activation_definition)` | Create a new activation |
| `update_activation(activation_id, updates)` | Update activation |
| `delete_activation(activation_id)` | Delete activation |
| `get_activation_data(activation_id)` | Get activation audience data |
| `list_activation_targets()` | List activation targets |
| `get_activation_target(target_id)` | Get target details |
| `create_activation_target(target_definition)` | Create activation target |
| `update_activation_target(target_id, updates)` | Update activation target |
| `list_activation_external_platforms()` | List external platforms |

### Data Streams
| Tool | Description |
|------|-------------|
| `list_data_streams()` | List all data streams |
| `get_data_stream(stream_name)` | Get data stream details |
| `create_data_stream(stream_definition)` | Create a new data stream |
| `update_data_stream(stream_name, updates)` | Update data stream |
| `delete_data_stream(stream_name)` | Delete data stream |
| `run_data_stream(stream_name)` | Run data stream |

### Data Transforms
| Tool | Description |
|------|-------------|
| `list_data_transforms()` | List all data transforms |
| `get_data_transform(transform_name)` | Get transform details |
| `create_data_transform(transform_definition)` | Create a new data transform |
| `update_data_transform(transform_name, updates)` | Update data transform |
| `delete_data_transform(transform_name)` | Delete data transform |
| `run_data_transform(transform_name)` | Run transform |
| `cancel_data_transform(transform_name)` | Cancel running transform |
| `retry_data_transform(transform_name)` | Retry failed transform |
| `get_transform_run_history(transform_name)` | Get transform run history |
| `get_transform_schedule(transform_name)` | Get transform schedule |
| `update_transform_schedule(transform_name, schedule)` | Update schedule |
| `validate_data_transform(transform_definition)` | Validate transform definition |

### Connections
| Tool | Description |
|------|-------------|
| `list_connections(connector_type)` | List all connections |
| `get_connection(connection_id)` | Get connection details |
| `update_connection(connection_id, updates)` | Update connection |
| `delete_connection(connection_id)` | Delete connection |
| `replace_connection(connection_id, definition)` | Replace connection |
| `get_connection_objects(connection_id)` | Get available objects |
| `get_connection_schema(connection_id)` | Get connection schema |
| `get_connection_endpoints(connection_id)` | Get connection endpoints |
| `get_connection_databases(connection_id)` | Get available databases |
| `get_connection_database_schemas(connection_id)` | Get database schemas |
| `get_connection_object_fields(connection_id, resource)` | Get object fields |
| `preview_connection_object(connection_id, resource)` | Preview records |
| `test_connection(connection_id)` | Test a connection |
| `test_connections()` | Bulk test connections |
| `run_connection_action(connection_id, action)` | Run connection action |
| `list_connectors()` | List available connector types |
| `get_connector(connector_type)` | Get connector details |

### Data Lake Objects (DLOs)
| Tool | Description |
|------|-------------|
| `list_data_lake_objects()` | List all DLOs (raw ingested data) |
| `get_data_lake_object(object_name)` | Get DLO details |
| `create_data_lake_object(object_definition)` | Create a new DLO |
| `update_data_lake_object(object_name, updates)` | Update DLO |
| `delete_data_lake_object(object_name)` | Delete DLO |

### Data Model Objects (DMOs)
| Tool | Description |
|------|-------------|
| `list_data_model_objects()` | List all DMOs (canonical entities) |
| `get_data_model_object(object_name)` | Get DMO details |
| `create_data_model_object(object_definition)` | Create a new DMO |
| `update_data_model_object(object_name, updates)` | Update DMO |
| `delete_data_model_object(object_name)` | Delete DMO |
| `get_dmo_relationships(object_name)` | Get DMO relationships |
| `create_dmo_relationship(object_name, definition)` | Create relationship |
| `delete_dmo_relationship(relationship_name)` | Delete relationship |
| `list_data_model_object_mappings(dmo_name)` | List DLO-to-DMO mappings |
| `get_data_model_object_mapping(mapping_name)` | Get mapping details |
| `create_data_model_object_mapping(mapping_definition)` | Create mapping |
| `delete_dmo_mapping(mapping_name)` | Delete mapping |

### Data Spaces
| Tool | Description |
|------|-------------|
| `list_data_spaces()` | List all data spaces |
| `get_data_space(space_name)` | Get data space details |
| `create_data_space(space_definition)` | Create a new data space |
| `update_data_space(space_name, updates)` | Update data space |
| `get_data_space_members(space_name)` | Get objects in data space |
| `get_data_space_member(space_name, member)` | Get specific member |
| `update_data_space_members(space_name, members)` | Update members |

### Calculated Insights
| Tool | Description |
|------|-------------|
| `list_calculated_insights()` | List available calculated insights |
| `get_calculated_insight(api_name)` | Get insight details |
| `create_calculated_insight(insight_definition)` | Create a new insight |
| `update_calculated_insight(api_name, updates)` | Update insight |
| `delete_calculated_insight(api_name)` | Delete insight |
| `run_calculated_insight(api_name)` | Run insight calculation |
| `query_calculated_insight(...)` | Query pre-aggregated metrics |
| `get_insight_metadata(ci_name)` | Get insight metadata |

### Data Graphs
| Tool | Description |
|------|-------------|
| `list_data_graphs()` | List available data graphs |
| `get_data_graph(graph_name)` | Get data graph details |
| `create_data_graph(graph_definition)` | Create a new data graph |
| `delete_data_graph(graph_name)` | Delete data graph |
| `refresh_data_graph(graph_name)` | Refresh data graph |
| `get_data_graph_metadata()` | Get all graph metadata |
| `query_data_graph(graph_name, record_id, lookup_keys)` | Query unified profiles |

### Identity Resolution
| Tool | Description |
|------|-------------|
| `list_identity_rulesets()` | List identity resolution rulesets |
| `get_identity_ruleset(ruleset_name)` | Get ruleset details |
| `create_identity_ruleset(ruleset_definition)` | Create a new ruleset |
| `update_identity_ruleset(ruleset_name, updates)` | Update ruleset |
| `delete_identity_ruleset(ruleset_name)` | Delete ruleset |
| `run_identity_resolution(ruleset_name)` | Run identity resolution |
| `lookup_unified_id(...)` | Look up unified IDs from source records |

### AI & ML
| Tool | Description |
|------|-------------|
| `list_ml_models()` | List all ML models |
| `get_ml_model(model_name)` | Get ML model details |
| `update_ml_model(model_name, updates)` | Update ML model |
| `delete_ml_model(model_name)` | Delete ML model |
| `get_prediction(model_name, input_data)` | Get predictions |
| `list_model_artifacts()` | List model artifacts |
| `get_model_artifact(artifact_name)` | Get artifact details |
| `update_model_artifact(artifact_name, updates)` | Update artifact |
| `delete_model_artifact(artifact_name)` | Delete artifact |
| `list_model_setup_versions(model_setup_id)` | List setup versions |
| `get_model_setup_version(model_setup_id, version_id)` | Get version details |
| `create_model_setup_version(model_setup_id, definition)` | Create version |
| `update_model_setup_version(...)` | Update version |
| `list_model_setup_partitions(...)` | List partitions |
| `get_model_setup_partition(...)` | Get partition details |
| `create_data_alert(alert_definition)` | Create data alert |
| `update_data_alert(alert_id, updates)` | Update data alert |

### Document AI
| Tool | Description |
|------|-------------|
| `list_document_ai_configs()` | List Document AI configurations |
| `get_document_ai_config(config_id)` | Get configuration details |
| `update_document_ai_config(config_id, updates)` | Update configuration |
| `delete_document_ai_config(config_id)` | Delete configuration |
| `run_document_ai(config_id)` | Run Document AI extraction |
| `extract_document_data(config_name, document_data)` | Extract document data |
| `generate_document_schema(request_data)` | Generate schema from document |
| `get_document_ai_global_config()` | Get global settings |

### Semantic Search
| Tool | Description |
|------|-------------|
| `list_semantic_searches()` | List semantic search indexes |
| `get_semantic_search(search_name)` | Get semantic search details |
| `create_semantic_search(search_definition)` | Create search index |
| `update_semantic_search(search_id, updates)` | Update search index |
| `delete_semantic_search(search_id)` | Delete search index |
| `get_semantic_search_config()` | Get global search config |

### Data Actions
| Tool | Description |
|------|-------------|
| `list_data_actions()` | List event-driven automation rules |
| `get_data_action(api_name)` | Get data action details |
| `create_data_action(action_definition)` | Create a new data action |
| `update_data_action(api_name, updates)` | Update data action |
| `delete_data_action(api_name)` | Delete data action |
| `create_data_action_target(target_definition)` | Create a new data action target |
| `list_data_action_targets()` | List webhook/external targets |
| `get_data_action_target(api_name)` | Get target details |
| `delete_data_action_target(api_name)` | Delete target |
| `get_data_action_target_signing_key(api_name)` | Generate signing key |

### Data Clean Room
| Tool | Description |
|------|-------------|
| `list_data_clean_room_collaborations()` | List collaborations |
| `get_data_clean_room_collaboration(id)` | Get collaboration details |
| `create_data_clean_room_collaboration(definition)` | Create collaboration |
| `update_data_clean_room_collaboration(id, updates)` | Update collaboration |
| `delete_data_clean_room_collaboration(id)` | Delete collaboration |
| `accept_data_clean_room_collaboration_invitation(id)` | Accept invitation |
| `reject_data_clean_room_collaboration_invitation(id)` | Reject invitation |
| `run_data_clean_room_collaboration(id, payload)` | Run collaboration |
| `list_data_clean_room_collaboration_jobs(id)` | List jobs |
| `get_data_clean_room_query_job(id, job_id)` | Get job details |
| `list_data_clean_room_providers()` | List providers |
| `get_data_clean_room_provider(id)` | Get provider details |
| `create_data_clean_room_provider(definition)` | Create provider |
| `update_data_clean_room_provider(id, updates)` | Update provider |
| `delete_data_clean_room_provider(id)` | Delete provider |
| `list_data_clean_room_provider_templates(id)` | List provider templates |
| `list_data_clean_room_templates()` | List all templates |
| `list_data_clean_room_specifications()` | List specifications |
| `create_data_clean_room_specification(definition)` | Create specification |

### Private Network Routes
| Tool | Description |
|------|-------------|
| `list_private_network_routes()` | List all private network routes |
| `get_private_network_route(route_id)` | Get route details |
| `create_private_network_route(route_definition)` | Create a new route |
| `delete_private_network_route(route_id)` | Delete a route |

### Data Kits
| Tool | Description |
|------|-------------|
| `get_data_kit_component_dependencies(...)` | Get component dependencies |
| `get_data_kit_deployment_status(...)` | Get deployment status |
| `undeploy_data_kit_component(...)` | Undeploy components |

### Admin & Monitoring
| Tool | Description |
|------|-------------|
| `get_limits()` | Get API limits and usage |
| `connect_api_request(method, endpoint, ...)` | Raw API access |

## Agentic Workflow Tips

### autoApprove Settings
Safe to auto-approve (read-only):
- All `list_*` tools
- All `get_*` tools (except `get_prediction`)
- `describe_table`, `describe_table_full`
- `search_tables`, `explore_table`
- `validate_query`, `format_sql`

Requires approval:
- `query` - Executes SQL
- `query_calculated_insight`, `query_data_graph` - Queries data
- `create_*`, `update_*`, `delete_*` - Modifies data
- `run_*`, `publish_*`, `deactivate_*` - Executes pipelines/state changes
- `extract_document_data`, `get_prediction` - Processes data
- `connect_api_request` - Raw API access

### Recommended Workflow
1. Use `search_tables(keyword)` or `list_tables()` to find relevant tables
2. Use `describe_table_full(table)` to understand schema and field types
3. Use `get_relationships(entity_name)` to understand how to JOIN tables
4. Use `validate_query(sql)` to check SQL before execution
5. Use `query(sql)` to execute the validated query

### Data Cloud SQL Tips
- Use PostgreSQL dialect
- Always quote identifiers: `SELECT "ssot__FirstName__c" FROM "ssot__Individual__dlm"`
- Field names follow pattern: `ssot__FieldName__c`
- Table names follow pattern: `ssot__EntityName__dlm` (Data Lake Model)
- Use `explore_table()` to see sample data and understand column distributions

## File Reference

| File/Directory | Purpose |
|----------------|---------|
| `server.py` | Thin MCP entry point (imports tools package) |
| `tools/` | Domain-specific tool modules (204 tools total) |
| `tools/base.py` | Shared mcp instance, session management |
| `clients/` | API client implementations |
| `clients/client.py` | Full ConnectAPIClient with all API methods |
| `clients/sql.py` | SQL query client (run_query) |
| `clients/auth.py` | SF CLI org discovery and authentication |
| `clients/validation.py` | SQL validation with sqlparse |
| `requirements.txt` | Python dependencies |
| `api-reference/API_REFERENCE.md` | Consolidated API endpoint reference |
