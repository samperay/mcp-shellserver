# Verified MCP documentation

This directory is the **local source of truth** for Model Context Protocol (MCP) when implementing this project.

When building or changing the MCP server:

1. Read this catalog first.
2. Use the snapshots in this folder before relying on training data.
3. Prefer the **2026-07-28** protocol docs and **Python SDK v2** (`MCPServer` from `mcp.server`).
4. If a snapshot is missing a detail, fetch the canonical URL listed in [SOURCES.md](SOURCES.md) and update the snapshot.

## User-marked sources (canonical)

| Source | Canonical URL | Local snapshot |
| --- | --- | --- |
| MCP intro (spec docs 2026-07-28) | https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro | [mcp-intro.md](mcp-intro.md) |
| Official Python SDK | https://github.com/modelcontextprotocol/python-sdk | [python-sdk-readme.md](python-sdk-readme.md) |

## Supporting snapshots (fetched from those ecosystems)

| Topic | Canonical URL | Local snapshot |
| --- | --- | --- |
| Protocol doc index | https://modelcontextprotocol.io/llms.txt | [protocol-llms-index.md](protocol-llms-index.md) |
| Server concepts (tools, resources, prompts) | https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts | [mcp-server-concepts.md](mcp-server-concepts.md) |
| Build a Python MCP server (weather tutorial, Python only) | https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server | [mcp-build-server-python.md](mcp-build-server-python.md) |
| Python SDK site | https://py.sdk.modelcontextprotocol.io/ | [python-sdk-docs.md](python-sdk-docs.md) |
| Python SDK get started | https://py.sdk.modelcontextprotocol.io/get-started/ | [python-sdk-get-started.md](python-sdk-get-started.md) |
| Python SDK servers | https://py.sdk.modelcontextprotocol.io/servers/ | [python-sdk-servers.md](python-sdk-servers.md) |

## Implementation notes for this repo

- Package: `mcp[cli]` (this project already depends on `mcp[cli]>=2.1.1`).
- Server class: `from mcp.server import MCPServer`.
- Tools: `@mcp.tool()`, resources: `@mcp.resource("uri://{param}")`.
- Spec line: **2026-07-28**. Do not use v1 FastMCP APIs unless a snapshot says otherwise.
- STDIO servers must not write to stdout (`print`); use `logging` (stderr).
