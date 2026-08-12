from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Test MCP Server")


@mcp.tool()
def hello() -> str:
    """Return a simple test message."""
    return "Hello from MCP!"


if __name__ == "__main__":
    mcp.run(transport="stdio")