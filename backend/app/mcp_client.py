import os
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from backend.app.core.config import settings

class TravelMCPClient:
    async def __aenter__(self):
        self.stack = AsyncExitStack()
        script = settings.mcp_server_script
        if not os.path.isabs(script): script = os.path.abspath(script)
        params = StdioServerParameters(command=settings.mcp_python, args=[script], env=os.environ.copy())
        read, write = await self.stack.enter_async_context(stdio_client(params))
        self.session = await self.stack.enter_async_context(ClientSession(read, write))
        await self.session.initialize()
        return self

    async def __aexit__(self, *args): await self.stack.aclose()
    async def list_tools(self): return (await self.session.list_tools()).tools
    async def call_tool(self, name, arguments): return await self.session.call_tool(name, arguments)
