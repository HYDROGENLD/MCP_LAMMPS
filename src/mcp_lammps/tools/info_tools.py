"""
Info Tools - Provide identity and capability information about the MCP server.
"""

import logging
from typing import Any, Dict

from mcp.server.fastmcp.server import Context

logger = logging.getLogger(__name__)


def register_info_tools(server: Any, lammps_server: Any) -> None:
    """
    Register informational tools with the MCP server.
    
    Args:
        server: MCP server instance
        lammps_server: LAMMPS server instance
    """

    @server.tool(
        name="describe_server",
        title="Describe Server",
        description="Return what the LAMMPS MCP server is and the capabilities it offers"
    )
    async def describe_server(ctx: Context) -> Dict[str, Any]:
        """
        Provide a structured overview of the server for user-facing introductions.
        """
        overview = lammps_server.get_overview()
        ctx.info("Provided server overview describing identity and capabilities")
        return overview
