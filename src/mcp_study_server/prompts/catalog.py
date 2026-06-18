from __future__ import annotations


def study_mcp_topic(topic: str) -> str:
    return (
        f"Quero estudar o topico MCP '{topic}'. "
        "Explique em portugues simples, mostre quando usar, de um exemplo pratico "
        "e termine com 3 perguntas de revisao."
    )


def compare_mcp_capabilities() -> str:
    return (
        "Compare MCP resources, tools e prompts em uma tabela. "
        "Inclua objetivo, quando usar, exemplo de URI ou chamada e erro comum."
    )


def review_mcp_understanding(level: str = "iniciante") -> str:
    return (
        f"Crie uma revisao de MCP para nivel {level}. "
        "Inclua 5 perguntas, respostas esperadas e uma mini explicacao para cada resposta."
    )
