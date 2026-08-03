"""MCP Tools registration for PyGo framework."""

from mcp.tools import Tool, ToolType

def register_tools():
    """Register all PyGo MCP tools."""
    return [
        Tool(
            name="pygo_status",
            description="Get current status of PyGo framework and installed modules",
            type=ToolType.CALLABLE,
            callable=_pygo_status,
        ),
        Tool(
            name="pygo_modules",
            description="List, search, or install PyGo modules",
            type=ToolType.CALLABLE,
            callable=_pygo_modules,
        ),
        Tool(
            name="pygo_generate",
            description="Generate Python and Go code from .pgo schema definitions",
            type=ToolType.CALLABLE,
            callable=_pygo_generate,
        ),
        Tool(
            name="pygo_schema",
            description="Query and inspect PyGo type schema (models, enums, relations)",
            type=ToolType.CALLABLE,
            callable=_pygo_schema,
        ),
        Tool(
            name="pygo_help",
            description="Get documentation and examples for PyGo concepts",
            type=ToolType.CALLABLE,
            callable=_pygo_help,
        ),
    ]


# Import the implementations from server.py
from .server import (
    _pygo_status,
    _pygo_modules,
    _pygo_generate,
    _pygo_schema,
    _pygo_help,
)
