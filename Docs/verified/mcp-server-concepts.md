# Understanding MCP servers

> Snapshot of https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts (2026-08-26)

MCP servers expose capabilities to AI applications through standardized protocol interfaces.

## Core server features

| Feature | Explanation | Who controls it |
| --- | --- | --- |
| **Tools** | Functions the LLM can call (APIs, writes, actions) | Model |
| **Resources** | Read-only data for context (files, schemas, docs) | Application |
| **Prompts** | Pre-built instruction templates | User |

### Tools

Schema-defined operations. Protocol: `tools/list`, `tools/call`. Hosts may require user consent before execution.

### Resources

URI-addressed data with a MIME type. Direct resources (fixed URIs) and resource templates (parameterized URIs). Protocol: `resources/list`, `resources/templates/list`, `resources/read`. Clients can subscribe to updates via `subscriptions/listen`.

### Prompts

Named templates with arguments. Protocol: `prompts/list`, `prompts/get`. User-invoked (slash commands, palettes), not auto-triggered.
