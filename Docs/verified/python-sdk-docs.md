# MCP Python SDK (site)

> Snapshot of https://py.sdk.modelcontextprotocol.io/ (2026-08-26)

This documents v2, the current stable release line.

The Model Context Protocol (MCP) lets applications provide context to LLMs in a standardized way, separating the concern of providing context from the LLM interaction itself.

With the official Python SDK you can:

- Build MCP servers that expose tools, resources, and prompts to any MCP host.
- Build MCP clients that connect to any MCP server.
- Speak every standard transport: stdio, Streamable HTTP, and SSE.

## Requirements

Python 3.10+.

## Installation

```bash
uv add "mcp[cli]"
# or: pip install "mcp[cli]"
```

## Example

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"
```

Run with the Inspector:

```bash
uv run mcp dev server.py
```

The Inspector is a Node.js app; `mcp dev` needs `npx` on `PATH`.

You did not write JSON Schema, request parsing, serialization, validation, or protocol handling. Type hints and docstrings are enough.

## Where to go next

- Get started: https://py.sdk.modelcontextprotocol.io/get-started/
- Clients: https://py.sdk.modelcontextprotocol.io/client/
- Add to an existing FastAPI/Starlette app: see SDK “Add to an existing app”
- Troubleshooting: https://py.sdk.modelcontextprotocol.io/ (Troubleshooting)
- What's new in v2: https://py.sdk.modelcontextprotocol.io/whats-new/
- Migration: https://py.sdk.modelcontextprotocol.io/migration/
- API reference: https://py.sdk.modelcontextprotocol.io/api/mcp/
- LLM indexes: https://py.sdk.modelcontextprotocol.io/llms.txt and llms-full.txt
