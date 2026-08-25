import os

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from tools.airtrail import AirtrailTools


def _csv_env(name: str) -> list[str]:
    return [item.strip() for item in os.getenv(name, "").split(",") if item.strip()]


allowed_hosts = _csv_env("MCP_ALLOWED_HOSTS")
if not allowed_hosts:
    raise RuntimeError(
        "MCP_ALLOWED_HOSTS must contain the public MCP hostname before startup"
    )

mcp = FastMCP(
    "AirTrail MCP",
    host="0.0.0.0",
    port=8000,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=allowed_hosts,
        allowed_origins=_csv_env("MCP_ALLOWED_ORIGINS"),
    ),
)

# Register all tools
airtrail_tools = AirtrailTools(mcp)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
