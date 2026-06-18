from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from mcp_study_server.prompts import (
    compare_mcp_capabilities as build_compare_mcp_capabilities_prompt,
    review_mcp_understanding as build_review_mcp_understanding_prompt,
    study_mcp_topic as build_study_mcp_topic_prompt,
)
from mcp_study_server.resources import get_resource
from mcp_study_server.tools import (
    explain_concept as explain_concept_tool,
    list_topics,
    recommend_capability as recommend_capability_tool,
)


mcp = FastMCP("MCP Study Server")


@mcp.resource("mcp-study://app/purpose")
def app_purpose() -> str:
    """Explain what this study application is for."""
    return get_resource("app/purpose")


@mcp.resource("mcp-study://concepts/mcp")
def mcp_concept() -> str:
    """Explain what Model Context Protocol is."""
    return get_resource("concepts/mcp")


@mcp.resource("mcp-study://concepts/capabilities")
def capabilities_concept() -> str:
    """Explain the difference between resources, tools and prompts."""
    return get_resource("concepts/capabilities")


@mcp.resource("mcp-study://concepts/architecture")
def architecture_concept() -> str:
    """Explain the roles of MCP server, client and host."""
    return get_resource("concepts/architecture")


@mcp.resource("mcp-study://examples/study-flow")
def study_flow_example() -> str:
    """Show a simple MCP study flow."""
    return get_resource("examples/study-flow")


@mcp.tool()
def list_study_topics() -> list[str]:
    """List MCP concepts available in this study server."""
    return list_topics()


@mcp.tool()
def explain_concept(concept: str) -> dict[str, str]:
    """Return a structured explanation for an MCP concept."""
    return explain_concept_tool(concept)


@mcp.tool()
def recommend_capability(scenario: str) -> dict[str, str]:
    """Recommend whether a scenario should use a resource, tool or prompt."""
    return recommend_capability_tool(scenario)


@mcp.prompt()
def study_mcp_topic(topic: str) -> str:
    """Create a guided study prompt for an MCP topic."""
    return build_study_mcp_topic_prompt(topic)


@mcp.prompt()
def compare_mcp_capabilities() -> str:
    """Create a prompt to compare MCP resources, tools and prompts."""
    return build_compare_mcp_capabilities_prompt()


@mcp.prompt()
def review_mcp_understanding(level: str = "iniciante") -> str:
    """Create a review prompt for checking MCP understanding."""
    return build_review_mcp_understanding_prompt(level)


if __name__ == "__main__":
    mcp.run(transport="stdio")
