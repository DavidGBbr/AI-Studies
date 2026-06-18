# Design - langgraph-basic

## Architecture

O projeto usa um unico grafo LangGraph para analisar tarefas com Ollama e rotear o state para o handler correto.

```text
START
  -> normalize_task
  -> analyze_task
  -> conditional edge by category
     -> study_handler
     -> work_handler
     -> personal_handler
     -> urgent_handler
  -> END
```

## Studio Design

`langgraph.json` aponta para `src/langgraph_basic/studio.py:graph` e registra o grafo com o nome `task_router`.

`studio.py` exporta um grafo compilado para o LangGraph Studio. A CLI continua usando `run_task`, entao o entrypoint visual e o entrypoint de terminal ficam separados.

O objetivo do Studio nesta branch e permitir observar a execucao passo a passo: `normalize_task`, `analyze_task`, `route_by_category` e o handler final.

## State Design

O state central e `TaskState`.

```text
task: texto original ou normalizado
category: categoria decidida pelo LLM local
classification_reason: motivo retornado pelo LLM local
selected_route: nome amigavel do fluxo escolhido
route_description: descricao do que esse fluxo representa
route_actions: exemplos de acoes executaveis nessa rota
recommendation: orientacao retornada pelo LLM local
next_step: acao sugerida pelo LLM local
```

## Node Design

- `normalize_task`: valida e normaliza a entrada.
- `analyze_task`: chama `ChatOllama` com structured output e atualiza o state.
- `study_handler`: adiciona campos amigaveis para um fluxo de estudo.
- `work_handler`: adiciona campos amigaveis para um fluxo de trabalho.
- `personal_handler`: adiciona campos amigaveis para um fluxo pessoal.
- `urgent_handler`: adiciona campos amigaveis para um fluxo urgente.

## Routing Design

`route_by_category` le `state["category"]` retornado pelo LLM e devolve a chave logica da rota.

A conditional edge mapeia essa chave para o node final correspondente.

Os nomes `study_handler`, `work_handler`, `personal_handler` e `urgent_handler` sao nomes internos dos nodes. A resposta final usa `selected_route`, `route_description` e `route_actions` para ficar mais digerivel para o usuario.

## Testing Strategy

- Testar uma entrada para cada categoria.
- Injetar um analisador fake nos testes para validar o grafo sem depender do Ollama.
- Testar rejeicao de tarefa vazia.

## Scope Control

Usar LLM apenas para analise estruturada da tarefa. Nao adicionar tools, memoria, RAG ou agentes nesta branch.
