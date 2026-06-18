import pytest

from mcp_study_server.prompts import study_mcp_topic
from mcp_study_server.resources import get_resource
from mcp_study_server.tools import explain_concept, list_topics, recommend_capability


def test_resources_explain_application_and_mcp():
    assert "aplicacao existe para estudar MCP" in get_resource("app/purpose")
    assert "Model Context Protocol" in get_resource("concepts/mcp")


def test_list_topics_contains_core_mcp_roles_and_capabilities():
    topics = list_topics()

    assert "resource" in topics
    assert "tool" in topics
    assert "prompt" in topics
    assert "server" in topics
    assert "client" in topics
    assert "host" in topics


def test_explain_concept_returns_structured_content():
    concept = explain_concept("resource")

    assert concept["name"] == "resource"
    assert "URI" in concept["short_explanation"]
    assert "mcp-study://concepts/mcp" in concept["example"]


@pytest.mark.parametrize(
    ("scenario", "expected"),
    [
        ("Preciso ler documentacao", "resource"),
        ("Preciso executar uma acao", "tool"),
        ("Preciso de um template de revisao", "prompt"),
    ],
)
def test_recommend_capability_maps_scenario_to_capability(scenario, expected):
    assert recommend_capability(scenario)["capability"] == expected


def test_unknown_concept_raises_clear_error():
    with pytest.raises(ValueError, match="Unknown concept"):
        explain_concept("database")


def test_prompt_builder_returns_reusable_instruction():
    prompt = study_mcp_topic("resources")

    assert "resources" in prompt
    assert "3 perguntas de revisao" in prompt
