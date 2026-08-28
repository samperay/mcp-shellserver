# Python SDK — Servers

> Snapshot of https://py.sdk.modelcontextprotocol.io/servers/ (2026-08-26)

An `MCPServer` exposes three primitives to a connected client. They differ by who decides to use them:

- A **tool** is an action the model picks and calls.
- A **resource** is read-only data the application chooses to read.
- A **prompt** is a message template a person invokes by name, from a menu or a slash command.

Around the three primitives:

- Completions: server-side autocomplete for prompt and resource-template arguments.
- Images, audio & icons: non-text tool results and server icons.
- Handling errors: errors the model can recover from vs ones it must never see.

What happens inside registered functions (`Context`, dependency injection, elicitation) is “Inside your handler” in the SDK docs.
