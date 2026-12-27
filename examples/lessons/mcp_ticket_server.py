"""Optional, local MCP SDK 1.x server. Only public fictional data."""
from mcp.server.fastmcp import FastMCP
from lesson_20 import get_ticket

mcp = FastMCP("fictional-ticket-service")
mcp.tool()(get_ticket)

if __name__ == "__main__":
    mcp.run(transport="stdio")
