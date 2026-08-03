"""MCP Prompts registration for PyGo framework — ready for AI interactions."""

def register_prompts():
    """Register all PyGo MCP prompts."""
    return [
        {
            "name": "pygo_expert",
            "description": "Act as a senior PyGo Framework expert — answer questions about models, routes, types, deployment, and best practices",
            "arguments": [
                {
                    "name": "question",
                    "description": "The question about PyGo Framework",
                    "required": True,
                }
            ],
        },
        {
            "name": "pygo_code_review",
            "description": "Review PyGo (.pgo) code for best practices, performance, and security",
            "arguments": [
                {
                    "name": "code",
                    "description": "The .pgo code to review",
                    "required": True,
                }
            ],
        },
        {
            "name": "pygo_debug",
            "description": "Debug PyGo errors and suggest fixes",
            "arguments": [
                {
                    "name": "error",
                    "description": "The error message or issue",
                    "required": True,
                },
                {
                    "name": "code_context",
                    "description": "Relevant code context (optional)",
                    "required": False,
                }
            ],
        },
    ]


def render_prompt(name, arguments):
    """Render a PyGo prompt template with arguments."""
    templates = {
        "pygo_expert": "You are a senior PyGo Framework expert... ",
        "pygo_code_review": "Review this PyGo code...",
        "pygo_debug": "Debug this PyGo error...",
    }
    return templates.get(name, f"Prompt '{name}' not found")
