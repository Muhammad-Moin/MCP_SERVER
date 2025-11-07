"""
FastMCP Calculator Server - STDIO Mode

This version runs with STDIO transport for direct Claude Desktop integration.
Use calculator_server.py for HTTP transport instead.
"""

from calculator_server import mcp

# Run the server with stdio transport
if __name__ == "__main__":
    mcp.run()  # Default stdio transport
