from __future__ import annotations


RESOURCE_DOCUMENTS: dict[str, str] = {
    "app/purpose": """# MCP Study Server

Esta aplicacao existe para estudar MCP de forma pratica.

Ela expoe resources, tools e prompts para mostrar como um host de IA pode descobrir contexto e capacidades externas por meio de um protocolo padronizado.
""",
    "concepts/mcp": """# O que e MCP

MCP, Model Context Protocol, e um protocolo para conectar sistemas de IA a ferramentas, dados e prompts externos.

Em vez de cada aplicacao criar uma integracao proprietaria diferente, um MCP server expoe capabilities padronizadas que um MCP client pode descobrir e chamar.
""",
    "concepts/capabilities": """# Resources, Tools e Prompts

Resources sao contexto que o modelo pode ler.

Tools sao funcoes que o modelo pode chamar com argumentos.

Prompts sao templates reutilizaveis de instrucao.

Uma boa regra pratica: use resource para ler, tool para fazer, prompt para orientar.
""",
    "concepts/architecture": """# Server, Client e Host

O MCP server expoe capabilities.

O MCP client se conecta ao server e fala o protocolo.

O MCP host e a aplicacao final usada pelo usuario ou agente. Exemplos: Claude Desktop, Cursor ou uma aplicacao propria.
""",
    "examples/study-flow": """# Exemplo de fluxo de estudo

1. O host lista os resources disponiveis.
2. O modelo le `mcp-study://concepts/capabilities`.
3. O modelo chama a tool `recommend_capability` para analisar um cenario.
4. O usuario pede revisao.
5. O host usa o prompt `review_mcp_understanding`.
""",
}


def get_resource(resource_name: str) -> str:
    try:
        return RESOURCE_DOCUMENTS[resource_name]
    except KeyError as error:
        raise ValueError(f"Unknown resource: {resource_name}") from error
