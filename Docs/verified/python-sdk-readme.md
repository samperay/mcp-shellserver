# MCP Python SDK

> Snapshot of https://github.com/modelcontextprotocol/python-sdk README (2026-08-26)

Python implementation of the Model Context Protocol (MCP).

**This is v2 of the MCP Python SDK, the current stable release line.** It supports the [2026-07-28 MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) (and every earlier revision).

Documentation: https://py.sdk.modelcontextprotocol.io/

- Get started: https://py.sdk.modelcontextprotocol.io/get-started/
- What's new in v2: https://py.sdk.modelcontextprotocol.io/whats-new/
- API reference: https://py.sdk.modelcontextprotocol.io/api/mcp/
- Migration guide: https://py.sdk.modelcontextprotocol.io/migration/

v1.x lives on the `v1.x` branch. `pip install mcp` now installs 2.x.

## What is MCP?

The Model Context Protocol lets you build servers that expose data and functionality to LLM applications in a secure, standardized way. With this SDK you can:

- **Build MCP servers** that expose tools, resources, and prompts to any MCP host
- **Build MCP clients** that connect to any MCP server
- Speak every standard transport: stdio, Streamable HTTP, and SSE

## Requirements

Python 3.10+.

## Installation

```bash
uv add "mcp[cli]"      # or: pip install "mcp[cli]"
```

The `cli` extra adds the `mcp` command-line tool (`mcp dev`, `mcp run`, `mcp install`).

## A server in 15 lines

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

Open it in the MCP Inspector:

```bash
uv run mcp dev server.py
```

Type hints are the schema. No JSON Schema, request parsing, or protocol handling is required in application code.

## A client in 10 lines

Serve over HTTP:

```bash
uv run mcp run server.py --transport streamable-http
```

```python
import asyncio

from mcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.call_tool("add", {"a": 1, "b": 2})
        print(result.structured_content)  # {'result': 3}


asyncio.run(main())
```

A URL means Streamable HTTP. `Client` can also launch a local server as a stdio subprocess.

License: MIT.
