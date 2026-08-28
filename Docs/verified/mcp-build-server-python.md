# Build an MCP server (Python excerpt)

> Snapshot of Python sections from https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server (2026-08-26)
>
> Full tutorial also covers TypeScript, Java, Kotlin, C#, PHP, Ruby, Rust, Swift, and Go. This snapshot keeps Python only.

Build a weather server with two tools: `get_alerts` and `get_forecast`. Complete sample: https://github.com/modelcontextprotocol/quickstart-resources/tree/main/weather-server-python

## Core MCP concepts

1. **Resources**: file-like data clients can read
2. **Tools**: functions the LLM can call (with user approval)
3. **Prompts**: pre-written templates for common tasks

This tutorial focuses on tools.

## Logging (STDIO)

Never write to stdout in a STDIO server. `print()` writes to stdout and corrupts JSON-RPC.

Use the standard library `logging` module (stderr). Create one logger per module with `logging.getLogger(__name__)`.

```python
import logging

logger = logging.getLogger(__name__)

# ❌ Bad (STDIO)
print("Processing request")

# ✅ Good (STDIO)
logger.info("Processing request")
```

HTTP-based servers may log to stdout.

## Requirements

- Python 3.10+
- Python MCP SDK **2.0.0 or higher**

## Project setup

```bash
uv init weather
cd weather
uv venv
source .venv/bin/activate
uv add "mcp[cli]"
```

## Server code (`weather.py`)

```python
from typing import Any

import httpx2
from mcp.server import MCPServer

mcp = MCPServer("weather")

NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"


async def make_nws_request(url: str) -> dict[str, Any] | None:
    """Make a request to the NWS API with proper error handling."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}
    async with httpx2.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None


def format_alert(feature: dict) -> str:
    """Format an alert feature into a readable string."""
    props = feature["properties"]
    return f"""
Event: {props.get("event", "Unknown")}
Area: {props.get("areaDesc", "Unknown")}
Severity: {props.get("severity", "Unknown")}
Description: {props.get("description", "No description available")}
Instructions: {props.get("instruction", "No specific instructions provided")}
"""


@mcp.tool()
async def get_alerts(state: str) -> str:
    """Get weather alerts for a US state.

    Args:
        state: Two-letter US state code (e.g. CA, NY)
    """
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"
    data = await make_nws_request(url)

    if not data or "features" not in data:
        return "Unable to fetch alerts or no alerts found."

    if not data["features"]:
        return "No active alerts for this state."

    alerts = [format_alert(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)


@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> str:
    """Get weather forecast for a location.

    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location
    """
    points_url = f"{NWS_API_BASE}/points/{latitude},{longitude}"
    points_data = await make_nws_request(points_url)

    if not points_data:
        return "Unable to fetch forecast data for this location."

    forecast_url = points_data["properties"]["forecast"]
    forecast_data = await make_nws_request(forecast_url)

    if not forecast_data:
        return "Unable to fetch detailed forecast."

    periods = forecast_data["properties"]["periods"]
    forecasts = []
    for period in periods[:5]:
        forecast = f"""
{period["name"]}:
Temperature: {period["temperature"]}°{period["temperatureUnit"]}
Wind: {period["windSpeed"]} {period["windDirection"]}
Forecast: {period["detailedForecast"]}
"""
        forecasts.append(forecast)

    return "\n---\n".join(forecasts)


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

`httpx2` ships with the SDK. `MCPServer` generates tool schemas from type hints and docstrings.

Run: `uv run weather.py` (stdio). Inspector: `uv run mcp dev weather.py`.

## Claude Desktop config (macOS)

`~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": [
        "--directory",
        "/ABSOLUTE/PATH/TO/PARENT/FOLDER/weather",
        "run",
        "weather.py"
      ]
    }
  }
}
```

Use an absolute path. You may need the full path to `uv` (`which uv`). Fully quit Claude Desktop after changing config (Cmd+Q, not just close window).

## Under the hood

1. Client sends the question
2. Model chooses tools
3. Client executes tools via the MCP server
4. Results go back to the model
5. Model replies in natural language

## Troubleshooting

- Claude MCP logs (macOS): `~/Library/Logs/Claude` — `mcp.log` and `mcp-server-SERVERNAME.log`
- Config must be valid JSON with absolute paths
- NWS tools only work for US locations
