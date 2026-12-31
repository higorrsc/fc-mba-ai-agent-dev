"""Account MCP Client"""

from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPServerParams
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset

from config import get_settings

settings = get_settings()

_HOST = settings.account_mcp_host
_PORT = settings.account_mcp_port
ACCOUNT_MCP_URL = f"http://{_HOST}:{_PORT}/mcp"


def create_account_toolset() -> McpToolset:
    """Toolset MCP do sistema de conta (servidor PRÓPRIO, streamable-http)"""

    return McpToolset(connection_params=StreamableHTTPServerParams(url=ACCOUNT_MCP_URL))
