"""Optional MCP SDK integration check; no provider model or network calls."""
import asyncio
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server = Path(__file__).with_name("mcp_ticket_server.py").resolve()
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert [tool.name for tool in tools.tools] == ["get_ticket"]
            print("Discovered:", tools.tools[0].inputSchema)
            good = await session.call_tool("get_ticket", {"ticket_id": "T1"})
            bad = await session.call_tool("get_ticket", {"ticket_id": "T2"})
            assert not good.isError
            assert any("T1: open" in getattr(item, "text", "") for item in good.content)
            assert bad.isError
            print("Known ticket returned:", good.content)
            print("Unknown ticket rejected:", bad.isError)


if __name__ == "__main__":
    asyncio.run(main())
