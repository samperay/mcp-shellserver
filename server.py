import logging
import subprocess
from pathlib import Path

from mcp.server import MCPServer

logger = logging.getLogger(__name__)

mcp = MCPServer("shellserver")

MCP_README_PATH = Path.home() / "Desktop" / "mcpreadme.md"


@mcp.tool()
def terminal(command: str) -> str:
    """Run a terminal command and return its output.

    Args:
        command: The shell command to execute.
    """
    logger.info("Running command: %s", command)
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=60,
    )
    parts = [
        f"exit_code: {result.returncode}",
        f"stdout:\n{result.stdout}",
        f"stderr:\n{result.stderr}",
    ]
    return "\n".join(parts)


@mcp.resource(
    "file://mcpreadme.md",
    name="mcpreadme",
    mime_type="text/markdown",
    description="MCP readme from the Desktop directory.",
)
def mcp_readme() -> str:
    """Read mcpreadme.md from the Desktop directory."""
    logger.info("Reading resource: %s", MCP_README_PATH)
    if not MCP_README_PATH.is_file():
        return f"File not found: {MCP_README_PATH}"
    return MCP_README_PATH.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run(transport="stdio")
