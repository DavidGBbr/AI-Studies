"""Graph export used by LangGraph Studio.

The Studio server imports the `graph` object from this module based on
`langgraph.json`. Keeping this in a separate file makes the Studio entrypoint
explicit while preserving the CLI and tests.
"""

from langgraph_basic.graph import build_graph


graph = build_graph()
