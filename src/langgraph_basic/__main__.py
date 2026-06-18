import argparse
import json

from langgraph_basic.graph import run_task


def main() -> None:
    parser = argparse.ArgumentParser(description="Classifica e roteia uma tarefa usando LangGraph.")
    parser.add_argument(
        "--model",
        default=None,
        help="Modelo local do Ollama. Padrao: valor de OLLAMA_MODEL ou llama3.1:8b.",
    )
    parser.add_argument(
        "--base-url",
        default=None,
        help="URL do Ollama. Padrao: valor de OLLAMA_BASE_URL ou configuracao do Ollama.",
    )
    parser.add_argument(
        "task",
        nargs="+",
        help="Tarefa em texto livre. Exemplo: Preciso estudar LangGraph hoje",
    )
    args = parser.parse_args()

    result = run_task(" ".join(args.task), model=args.model, base_url=args.base_url)
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
