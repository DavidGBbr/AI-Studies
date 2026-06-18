from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Concept:
    name: str
    short_explanation: str
    when_to_use: str
    example: str


CONCEPTS: dict[str, Concept] = {
    "resource": Concept(
        name="resource",
        short_explanation="Contexto enderecavel por URI que o host/modelo pode ler.",
        when_to_use="Use quando a IA precisa consultar informacao sem executar uma acao.",
        example="mcp-study://concepts/mcp",
    ),
    "tool": Concept(
        name="tool",
        short_explanation="Funcao chamavel pelo modelo com argumentos definidos.",
        when_to_use="Use quando a IA precisa executar uma acao, consultar uma API ou calcular algo.",
        example="recommend_capability(scenario='preciso ler documentacao')",
    ),
    "prompt": Concept(
        name="prompt",
        short_explanation="Template reutilizavel de instrucao para uma tarefa comum.",
        when_to_use="Use quando uma tarefa pede sempre o mesmo enquadramento ou formato.",
        example="study_mcp_topic(topic='resources')",
    ),
    "server": Concept(
        name="server",
        short_explanation="Processo que expoe resources, tools e prompts via MCP.",
        when_to_use="Use para disponibilizar capacidades externas para hosts de IA.",
        example="python -m mcp_study_server.server",
    ),
    "client": Concept(
        name="client",
        short_explanation="Componente que se conecta a um MCP server e chama o protocolo.",
        when_to_use="Use dentro de hosts ou scripts que precisam consumir um server MCP.",
        example="mcp_study_server.client_demo",
    ),
    "host": Concept(
        name="host",
        short_explanation="Aplicacao final que usa MCP para oferecer capacidades ao usuario/modelo.",
        when_to_use="Use quando falar da aplicacao que integra o modelo com um ou mais clients MCP.",
        example="Claude Desktop configurado com um MCP server local.",
    ),
}


def list_topics() -> list[str]:
    return sorted(CONCEPTS)


def explain_concept(concept: str) -> dict[str, str]:
    key = concept.strip().lower()
    try:
        item = CONCEPTS[key]
    except KeyError as error:
        raise ValueError(f"Unknown concept: {concept}") from error

    return {
        "name": item.name,
        "short_explanation": item.short_explanation,
        "when_to_use": item.when_to_use,
        "example": item.example,
    }


def recommend_capability(scenario: str) -> dict[str, str]:
    text = scenario.lower()

    if any(word in text for word in ["ler", "documentacao", "contexto", "informacao", "consultar"]):
        return {
            "capability": "resource",
            "reason": "O cenario pede leitura de contexto sem executar uma acao.",
            "example": "Exponha o conteudo como mcp-study://concepts/mcp.",
        }

    if any(word in text for word in ["executar", "criar", "calcular", "buscar", "api", "acao"]):
        return {
            "capability": "tool",
            "reason": "O cenario pede uma funcao chamavel com entrada e saida estruturadas.",
            "example": "Crie uma tool com nome claro e schema de argumentos.",
        }

    if any(word in text for word in ["template", "instrucao", "revisar", "estudar", "comparar"]):
        return {
            "capability": "prompt",
            "reason": "O cenario pede uma instrucao reutilizavel para guiar o modelo.",
            "example": "Crie um prompt como study_mcp_topic(topic='resources').",
        }

    return {
        "capability": "resource",
        "reason": "Na duvida, comece expondo contexto como resource antes de criar acoes.",
        "example": "Documente o conteudo como uma URI MCP e evolua depois se precisar de tool.",
    }
