import os
from collections.abc import Callable
from typing import Literal, NotRequired, TypedDict

from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field


Category = Literal["study", "work", "personal", "urgent"]


class TaskState(TypedDict):
    task: str
    category: NotRequired[Category]
    classification_reason: NotRequired[str]
    selected_route: NotRequired[str]
    route_description: NotRequired[str]
    route_actions: NotRequired[list[str]]
    recommendation: NotRequired[str]
    next_step: NotRequired[str]


class TaskAnalysis(BaseModel):
    category: Category = Field(
        description="Categoria principal da tarefa: study, work, personal ou urgent."
    )
    reason: str = Field(
        min_length=1,
        description="Motivo curto e obrigatorio da classificacao.",
    )
    recommendation: str = Field(
        min_length=1,
        description="Recomendacao pratica e obrigatoria para lidar com a tarefa.",
    )
    next_step: str = Field(
        min_length=1,
        description="Proximo passo concreto e obrigatorio para o usuario executar.",
    )


TaskAnalyzer = Callable[[str], TaskAnalysis]


def normalize_task(state: TaskState) -> TaskState:
    task = state["task"].strip()
    if not task:
        raise ValueError("A tarefa nao pode ficar vazia.")

    return {"task": task}


def create_ollama_task_analyzer(
    model: str | None = None,
    base_url: str | None = None,
) -> TaskAnalyzer:
    from langchain_ollama import ChatOllama

    llm = ChatOllama(
        model=model or os.getenv("OLLAMA_MODEL", "llama3.1:8b"),
        base_url=base_url or os.getenv("OLLAMA_BASE_URL"),
        temperature=0,
    )
    structured_llm = llm.with_structured_output(TaskAnalysis)

    def analyze(task: str) -> TaskAnalysis:
        try:
            result = structured_llm.invoke(
                [
                    (
                        "system",
                        "Voce classifica tarefas para um assistente de estudos. "
                        "Escolha exatamente uma categoria: study, work, personal ou urgent. "
                        "Use urgent quando houver prazo, risco, bloqueio ou necessidade imediata. "
                        "Preencha reason, recommendation e next_step com textos nao vazios. "
                        "Responda sempre no schema solicitado.",
                    ),
                    ("human", f"Tarefa do usuario: {task}"),
                ]
            )
            if isinstance(result, TaskAnalysis):
                return result
            return TaskAnalysis.model_validate(result)
        except Exception as exc:
            raise RuntimeError(
                "Nao foi possivel chamar o Ollama. Confira se o Ollama esta rodando "
                "e se o modelo configurado foi baixado."
            ) from exc

    return analyze


def make_analyze_task_node(analyzer: TaskAnalyzer):
    def analyze_task(state: TaskState) -> TaskState:
        analysis = analyzer(state["task"])
        return {
            "category": analysis.category,
            "classification_reason": analysis.reason,
            "recommendation": analysis.recommendation,
            "next_step": analysis.next_step,
        }

    return analyze_task


def route_by_category(state: TaskState) -> Category:
    return state["category"]


def study_handler(state: TaskState) -> TaskState:
    return {
        "selected_route": "Fluxo de estudo",
        "route_description": "Transforma a tarefa em uma sessao de aprendizado com pratica e revisao.",
        "route_actions": [
            "separar um bloco de estudo",
            "executar um exemplo pequeno",
            "registrar aprendizados e possiveis flashcards",
        ],
    }


def work_handler(state: TaskState) -> TaskState:
    return {
        "selected_route": "Fluxo de trabalho",
        "route_description": "Organiza a tarefa como uma entrega profissional com criterio de pronto.",
        "route_actions": [
            "identificar o entregavel esperado",
            "quebrar em passos verificaveis",
            "definir proxima acao e possiveis bloqueios",
        ],
    }


def personal_handler(state: TaskState) -> TaskState:
    return {
        "selected_route": "Fluxo pessoal",
        "route_description": "Converte a tarefa em uma acao simples de organizacao pessoal.",
        "route_actions": [
            "decidir se entra no calendario ou em lista rapida",
            "reduzir a tarefa para uma acao pequena",
            "definir quando executar",
        ],
    }


def urgent_handler(state: TaskState) -> TaskState:
    return {
        "selected_route": "Fluxo urgente",
        "route_description": "Prioriza reducao de risco e a menor acao util imediata.",
        "route_actions": [
            "confirmar prazo ou impacto",
            "executar a menor acao que reduz risco",
            "registrar o que causou a urgencia depois da resolucao",
        ],
    }


def build_graph(
    analyzer: TaskAnalyzer | None = None,
    model: str | None = None,
    base_url: str | None = None,
):
    analyzer = analyzer or create_ollama_task_analyzer(model=model, base_url=base_url)
    builder = StateGraph(TaskState)

    builder.add_node("normalize_task", normalize_task)
    builder.add_node("analyze_task", make_analyze_task_node(analyzer))
    builder.add_node("study_handler", study_handler)
    builder.add_node("work_handler", work_handler)
    builder.add_node("personal_handler", personal_handler)
    builder.add_node("urgent_handler", urgent_handler)

    builder.add_edge(START, "normalize_task")
    builder.add_edge("normalize_task", "analyze_task")
    builder.add_conditional_edges(
        "analyze_task",
        route_by_category,
        {
            "study": "study_handler",
            "work": "work_handler",
            "personal": "personal_handler",
            "urgent": "urgent_handler",
        },
    )
    builder.add_edge("study_handler", END)
    builder.add_edge("work_handler", END)
    builder.add_edge("personal_handler", END)
    builder.add_edge("urgent_handler", END)

    return builder.compile()


def run_task(
    task: str,
    analyzer: TaskAnalyzer | None = None,
    model: str | None = None,
    base_url: str | None = None,
) -> TaskState:
    graph = build_graph(analyzer=analyzer, model=model, base_url=base_url)
    return graph.invoke({"task": task})
