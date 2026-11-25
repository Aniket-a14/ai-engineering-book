import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters, stdio_client

async def main():
    server = Path(__file__).with_name("ch33_server.py")
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            result = await session.call_tool("add", {"a": 2, "b": 3})
            print("tool:", tools.tools[0].name)
            print("result:", result.content[0].text)
            print("transport: stdio")

asyncio.run(main())
