"""PyGo MCP Server — Model Context Protocol server for PyGo Framework."""

from mcp.server.fastapi import serve_app
from mcp.tools import Tool, ToolType
import json
import os

# PyGo Registry endpoint
REGISTRY_URL = os.getenv("PYGO_REGISTRY_URL", "https://raw.githubusercontent.com/pygo-labs/pygo-registry/main/registry.json")

# Mock registry data (replace with fetch in production)
MOCK_REGISTRY = {
    "version": "1.2.0",
    "modules": [
        {
            "name": "pygo-framework",
            "version": "1.2.0",
            "description": "Python + Go isomorphic web framework",
            "category": "core",
            "official": True,
        },
        {
            "name": "pygo-ui",
            "version": "0.2.0",
            "description": "Official UI component system — HTMX + Tailwind",
            "category": "ui",
            "official": True,
        },
        {
            "name": "pygo-admin",
            "version": "0.5.0",
            "description": "Advanced admin panel — DataTable, FormBuilder, RBAC",
            "category": "admin",
            "official": True,
        },
    ],
}


def create_app():
    return serve_app(
        server_name="pygo-mcp",
        version="0.1.0",
        description="MCP server for PyGo framework operations",
        tools=[
            Tool(
                name="pygo_status",
                description="Get current status of PyGo framework installation and modules",
                type=ToolType.CALLABLE,
                callable=_pygo_status,
            ),
            Tool(
                name="pygo_modules",
                description="List, search, or install PyGo modules from the registry",
                type=ToolType.CALLABLE,
                callable=_pygo_modules,
            ),
            Tool(
                name="pygo_generate",
                description="Generate Python and Go code from a .pgo schema definition",
                type=ToolType.CALLABLE,
                callable=_pygo_generate,
            ),
            Tool(
                name="pygo_schema",
                description="Query and inspect PyGo type schema (enums, models, relations)",
                type=ToolType.CALLABLE,
                callable=_pygo_schema,
            ),
            Tool(
                name="pygo_help",
                description="Get help and examples for PyGo concepts and syntax",
                type=ToolType.CALLABLE,
                callable=_pygo_help,
            ),
        ],
        prompts=[],
    )


def _pygo_status():
    """Get PyGo framework status."""
    return {
        "framework": "PyGo Framework",
        "version": "1.2.0",
        "installed_modules": ["pygo-framework", "pygo-ui", "pygo-admin"],
        "registry_url": REGISTRY_URL,
        "language_support": ["python", "go"],
        "ui_stack": ["htmx", "alpine.js", "tailwindcss"],
        "status": "ready",
    }


def _pygo_modules(action="list", query=None):
    """List, search, or install PyGo modules."""
    modules = MOCK_REGISTRY["modules"]

    if action == "list":
        return {"modules": modules, "total": len(modules)}
    elif action == "search" and query:
        results = [m for m in modules if query.lower() in m["name"].lower() or query.lower() in m["description"].lower()]
        return {"results": results, "query": query, "total": len(results)}
    elif action == "install":
        return {"status": "simulated", "message": f"Would install module(s) matching '{query}'"}
    else:
        return {"error": "Invalid action. Use 'list', 'search', or 'install'."}


def _pygo_generate(schema):
    """Generate Python and Go code from .pgo schema."""
    return {
        "schema": schema,
        "generated": {
            "python": f"# Generated from schema\n# PyGo Framework v1.2.0\n{schema}",
            "go": f"// Generated from schema\n// PyGo Framework v1.2.0\n{schema}",
        },
        "framework_version": "1.2.0",
    }


def _pygo_schema(model=None):
    """Query PyGo type schema."""
    schemas = {
        "User": {
            "type": "model",
            "fields": [
                {"name": "id", "type": "AutoID", "primary_key": True},
                {"name": "email", "type": "Email", "unique": True, "required": True},
                {"name": "name", "type": "String", "max_length": 100},
                {"name": "created_at", "type": "DateTime", "auto_now_add": True},
                {"name": "is_active", "type": "Boolean", "default": True},
            ],
            "relations": [{"name": "profile", "type": "ForeignKey", "to": "Profile"}],
        },
        "Status": {
            "type": "enum",
            "values": [
                {"name": "active", "value": 1},
                {"name": "inactive", "value": 2},
                {"name": "archived", "value": 3},
            ],
        },
    }

    if model:
        return {"schema": schemas.get(model, {"error": "Model not found"})}
    else:
        return {"schemas": schemas, "total": len(schemas)}


def _pygo_help(topic=None):
    """Get help and examples for PyGo concepts."""
    help_docs = {
        "models": {
            "title": "Modelos en PyGo",
            "description": "Define tus modelos de datos con .pgo",
            "example": "model User {\n  id: AutoID\n  email: Email(unique)\n  name: String(max_length=100)\n}",
        },
        "routes": {
            "title": "Rutas en PyGo",
            "description": "Define endpoints HTTP",
            "example": "get('/users')\ndef list_users():\n  return db.query(User).all()",
        },
        "generate": {
            "title": "Generación de código",
            "description": "PyGo genera código nativo para Python y Go",
            "example": "pygo gen —genera backend Python + servidor Go",
        },
    }

    if topic == "models":
        return {"result": help_docs["models"]}
    elif topic == "routes":
        return {"result": help_docs["routes"]}
    elif topic == "generate":
        return {"result": help_docs["generate"]}
    else:
        return {"topics": list(help_docs.keys()), "message": "Use pygo_help(topic) for specific help"}


def main():
    app = create_app()
    app.run(host="0.0.0.0", port=9090)


if __name__ == "__main__":
    main()
