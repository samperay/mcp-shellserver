# Python SDK — Get started

> Snapshot of https://py.sdk.modelcontextprotocol.io/get-started/ (2026-08-26)

These pages take you from install to a working, tested server: install the SDK, build your first server, connect it to a real host, and test it with an in-memory client.

Paste a complete example into `server.py` and open it in the MCP Inspector:

```bash
uv run mcp dev server.py
```

Every example in the SDK docs is a complete file under `docs_src/` in the SDK repository, and is exercised by the SDK test suite through an in-memory client:

```python
import pytest
from mcp import Client

from server import mcp


@pytest.mark.anyio
async def test_add() -> None:
    async with Client(mcp) as client:
        result = await client.call_tool("add", {"a": 1, "b": 2})
        assert result.structured_content == {"result": 3}
```

No subprocess, no port, no transport. `Client(mcp)` connects to the server object directly.

## Where to go next

- What a server exposes (tools, resources, prompts): https://py.sdk.modelcontextprotocol.io/servers/
- Inside the functions you register: SDK “Inside your handler”
- Transports (stdio, HTTP, existing FastAPI app): SDK “Running your server”
- Building a host: https://py.sdk.modelcontextprotocol.io/client/
