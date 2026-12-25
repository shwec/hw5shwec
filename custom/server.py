from mcp.server import MCPServer
from tools import ucl

mcp = MCPServer("UCL", version="1.0.0")

mcp.tool()(ucl)

if __name__ == "__main__":
    mcp.run(transport="stdio")