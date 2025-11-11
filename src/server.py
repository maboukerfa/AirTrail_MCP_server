from mcp.server.fastmcp import FastMCP
from clients.airtrail import AirtrailClient
from tools.airtrail import AirtrailTools

mcp = FastMCP("AirTrail MCP")

# Register all tools
airtrail_tools = AirtrailTools(mcp)
def my_main():
    mcp.run()

if __name__ == "__main__":
    mcp.run()