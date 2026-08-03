"""
PyGo MCP Server — Model Context Protocol server for PyGo Framework.

Gives AI assistants (Claude, Cursor, etc.) awareness of the PyGo framework:
modules, types, code generation, and registry operations.
"""

import sys
from mcp.server.fastapi import serve_app
from tools import register_tools
from prompts import register_prompts

def create_app():
    return serve_app(
        server_name="pygo-mcp",
        version="0.1.0",
        description="MCP server for PyGo framework operations",
        tools=register_tools(),
        prompts=register_prompts(),
    )

def main():
    app = create_app()
    app.run(host="0.0.0.0", port=9090)

if __name__ == "__main__":
    main()
