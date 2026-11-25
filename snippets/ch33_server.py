from mcp.server import MCPServer
server = MCPServer("BookDemo")
@server.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b
if __name__ == "__main__":
    server.run()
