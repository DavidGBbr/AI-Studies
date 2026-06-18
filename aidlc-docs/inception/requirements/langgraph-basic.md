# Requirements - langgraph-basic

## Intent

Criar uma branch de estudo para LangGraph com um projeto pequeno, executavel e bem documentado sobre fluxo com estado e roteamento condicional.

## Functional Requirements

- Receber uma tarefa em texto livre.
- Analisar a tarefa com LLM local via Ollama.
- Classificar a tarefa como `study`, `work`, `personal` ou `urgent` usando structured output.
- Usar um grafo LangGraph real com `StateGraph`.
- Representar pelo menos um state, varios nodes, edges fixas e uma conditional edge.
- Roteiar cada categoria para um handler especifico.
- Retornar a categoria, o motivo da classificacao, a rota amigavel escolhida, uma descricao da rota, exemplos de acoes, uma recomendacao e um proximo passo.
- Incluir CLI simples para executar o exemplo localmente.
- Incluir configuracao para LangGraph Studio visualizar o grafo passo a passo.
- Incluir testes automatizados para os caminhos principais.

## Non-Functional Requirements

- Nao depender de chave de API ou LLM externo; usar Ollama local.
- Usar `uv` para criar ambiente virtual, instalar dependencias e executar verificacoes.
- Manter o codigo pequeno e didatico.
- Explicar os conceitos tecnicos no README e em `docs/concepts.md`.
- Evitar misturar topicos de branches futuras como RAG, agents e memory.

## Acceptance Criteria

- `uv run python -m langgraph_basic "Preciso estudar LangGraph hoje"` executa o grafo quando o Ollama esta rodando e `llama3.1:8b` esta disponivel.
- `uv run pytest` cobre rotas `study`, `work`, `personal`, `urgent` e entrada vazia.
- `PYTHONUTF8=1 uv run langgraph dev` carrega o grafo `task_router` para visualizacao no Studio.
- A documentacao explica state, node, edge, conditional edge, handlers, START, END, compile, invoke, Ollama e structured output.
- O README da branch segue o template documentado em `docs/branch-template.md`.
