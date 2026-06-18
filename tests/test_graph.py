import pytest

from langgraph_basic.graph import TaskAnalysis, run_task


def analyzer_for(category):
    def analyze(task):
        return TaskAnalysis(
            category=category,
            reason=f"A tarefa foi classificada como {category} por um analisador fake.",
            recommendation=f"Recomendacao gerada para {category}: {task}",
            next_step=f"Proximo passo de {category}",
        )

    return analyze


def test_routes_study_task_to_study_handler():
    result = run_task("Preciso estudar LangGraph hoje", analyzer=analyzer_for("study"))

    assert result["category"] == "study"
    assert result["selected_route"] == "Fluxo de estudo"
    assert "Recomendacao gerada para study" in result["recommendation"]
    assert "executar um exemplo pequeno" in result["route_actions"]


def test_routes_work_task_to_work_handler():
    result = run_task(
        "Tenho uma reuniao com cliente sobre o ticket",
        analyzer=analyzer_for("work"),
    )

    assert result["category"] == "work"
    assert result["selected_route"] == "Fluxo de trabalho"


def test_routes_personal_task_to_personal_handler_by_default():
    result = run_task("Comprar cafe depois do almoco", analyzer=analyzer_for("personal"))

    assert result["category"] == "personal"
    assert result["selected_route"] == "Fluxo pessoal"


def test_routes_explicit_urgent_task_before_other_categories():
    result = run_task(
        "Preciso estudar RAG agora porque o prazo esta vencendo",
        analyzer=analyzer_for("urgent"),
    )

    assert result["category"] == "urgent"
    assert result["selected_route"] == "Fluxo urgente"
    assert result["classification_reason"]


def test_rejects_empty_task():
    with pytest.raises(ValueError, match="tarefa nao pode"):
        run_task("   ", analyzer=analyzer_for("personal"))
