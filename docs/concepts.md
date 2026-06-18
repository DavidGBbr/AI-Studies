# Conceitos de LangGraph nesta branch

## Visao geral

LangGraph permite modelar uma aplicacao como um grafo. Em vez de escrever uma funcao longa com muitos `if`, voce divide o fluxo em nodes pequenos e conecta esses nodes com edges.

Nesta branch, o grafo responde a uma pergunta simples:

```text
Qual fluxo de produto deve cuidar desta tarefa?
```

A decisao semantica e feita por um LLM local no Ollama. O LangGraph continua responsavel por manter o state, executar nodes e escolher o caminho via conditional edge.

## State

State e o objeto compartilhado entre os nodes do grafo.

No projeto, o state e definido por `TaskState`:

```python
class TaskState(TypedDict):
    task: str
    category: NotRequired[Category]
    classification_reason: NotRequired[str]
    selected_route: NotRequired[str]
    route_description: NotRequired[str]
    route_actions: NotRequired[list[str]]
    recommendation: NotRequired[str]
    next_step: NotRequired[str]
```

O state comeca com apenas a tarefa:

```python
{"task": "Preciso estudar LangGraph hoje"}
```

Depois o node de analise adiciona campos produzidos pelo LLM:

```python
{
    "category": "study",
    "classification_reason": "A tarefa pede estudo de um topico tecnico.",
    "recommendation": "Reserve um bloco curto e execute o exemplo.",
    "next_step": "Leia a documentacao e rode a CLI.",
}
```

Por fim, o handler escolhido pela rota adiciona uma descricao amigavel do fluxo que seria executado em um produto real:

```python
{
    "selected_route": "Fluxo de estudo",
    "route_description": "Transforma a tarefa em uma sessao de aprendizado com pratica e revisao.",
    "route_actions": [
        "separar um bloco de estudo",
        "executar um exemplo pequeno",
        "registrar aprendizados e possiveis flashcards",
    ],
}
```

## Node

Node e uma funcao executavel dentro do grafo.

Um node recebe o state atual:

```python
def normalize_task(state: TaskState) -> TaskState:
```

E retorna uma atualizacao parcial:

```python
return {"task": task}
```

Ele nao precisa retornar o state inteiro. O LangGraph combina a atualizacao com o state existente.

Nesta branch existem estes nodes:

- `normalize_task`: limpa o texto de entrada e rejeita tarefa vazia.
- `analyze_task`: chama o Ollama e atualiza o state com a analise estruturada.
- `study_handler`: prepara um fluxo de estudo com pratica e revisao.
- `work_handler`: prepara um fluxo de trabalho com entregavel e criterio de pronto.
- `personal_handler`: prepara um fluxo pessoal com organizacao simples.
- `urgent_handler`: prepara um fluxo urgente focado em reduzir risco primeiro.

## LLM node com Ollama

O node `analyze_task` nao usa regras fixas como `if "estudar" in task`.

Ele chama um modelo local via `ChatOllama`:

```python
llm = ChatOllama(model="llama3.1:8b", temperature=0)
structured_llm = llm.with_structured_output(TaskAnalysis)
```

`TaskAnalysis` e um schema Pydantic:

```python
class TaskAnalysis(BaseModel):
    category: Category
    reason: str
    recommendation: str
    next_step: str
```

Isso e importante porque LLMs geram texto livre por padrao. Com structured output, o grafo recebe campos previsiveis e pode rotear com seguranca.

## Edge

Edge e uma ligacao fixa entre nodes.

Exemplo do projeto:

```python
builder.add_edge(START, "normalize_task")
builder.add_edge("normalize_task", "analyze_task")
```

Isso significa:

```text
START -> normalize_task -> analyze_task
```

Sempre que o grafo comeca, ele passa por `normalize_task`. Depois sempre passa por `analyze_task`.

## Conditional edge

Conditional edge e uma ligacao dinamica.

Depois de `analyze_task`, o proximo node depende de `state["category"]`, que veio do LLM:

```python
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
```

A funcao `route_by_category` le o state:

```python
def route_by_category(state: TaskState) -> Category:
    return state["category"]
```

Se ela retornar `study`, o grafo executa `study_handler`. Se retornar `urgent`, executa `urgent_handler`.

Essa e a principal diferenca para uma chain linear: o caminho pode mudar conforme o state.

## Handler

Handler e o node que recebe o state depois da conditional edge.

O nome tecnico do node e util para o grafo, mas nao precisa aparecer como resposta principal para o usuario. Por isso, os handlers desta branch retornam campos mais naturais:

- `selected_route`: nome amigavel do fluxo escolhido.
- `route_description`: o que esse fluxo representa.
- `route_actions`: exemplos de acoes que um produto real poderia executar nessa rota.

Exemplo:

```python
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
```

Em um sistema maior, esse handler poderia acionar outros nodes, chamar tools, abrir uma tarefa, criar um checklist ou montar uma resposta especifica para aquele tipo de fluxo.

## START e END

`START` e o ponto de entrada do grafo. `END` e o ponto de saida.

Eles nao sao nodes de negocio. Eles indicam para o LangGraph onde a execucao comeca e onde termina.

Nesta branch:

```python
builder.add_edge(START, "normalize_task")
builder.add_edge("study_handler", END)
```

## Compile

Antes de executar, o grafo precisa ser compilado:

```python
graph = builder.compile()
```

A compilacao valida e prepara a definicao criada com `StateGraph`.

## Invoke

`invoke` executa o grafo com um state inicial:

```python
result = graph.invoke({"task": "Preciso estudar LangGraph hoje"})
```

O resultado final e o state depois de passar pelos nodes escolhidos.

## LangGraph Studio

LangGraph Studio e a interface visual para inspecionar a execucao do grafo.

Nesta branch, ele e util porque mostra exatamente a parte que queremos estudar:

- o state inicial com `task`;
- o node `normalize_task` limpando a entrada;
- o node `analyze_task` chamando o Ollama e preenchendo `category`;
- a conditional edge usando `route_by_category`;
- o handler escolhido no final.

O arquivo `langgraph.json` registra o grafo com o nome `task_router`:

```json
{
  "dependencies": ["."],
  "graphs": {
    "task_router": "./src/langgraph_basic/studio.py:graph"
  },
  "env": ".env.example"
}
```

O arquivo `src/langgraph_basic/studio.py` exporta o grafo compilado:

```python
from langgraph_basic.graph import build_graph


graph = build_graph()
```

Para abrir o Studio:

```bash
PYTHONUTF8=1 uv run langgraph dev
```

O `PYTHONUTF8=1` evita erro de encoding em terminais Windows ao imprimir a saida do CLI do LangGraph.

Depois use um input como:

```json
{
  "task": "Preciso estudar LangGraph hoje"
}
```

Visualmente, o ponto principal e observar qual handler a conditional edge escolheu depois que `analyze_task` preencheu `category`.

## Por que usar Ollama aqui

Um classificador por palavras-chave e bom para explicar conditional edge, mas fica longe de um fluxo real. Na pratica, tarefas podem ser ambiguas:

```text
Preciso revisar a apresentacao do cliente antes da call de amanha
```

Essa frase pode envolver estudo, trabalho e urgencia. Um LLM local consegue avaliar contexto, intencao e prioridade melhor do que uma lista fixa de substrings.

O Ollama entra para manter o estudo local, sem chave de API e sem custo por chamada.

## Fluxo completo

```text
Input state
  { task }
    |
    v
START
    |
    v
normalize_task
  { task normalizada }
    |
    v
analyze_task
  { category, classification_reason, recommendation, next_step }
    |
    v
conditional edge
    | study    -> study_handler
    | work     -> work_handler
    | personal -> personal_handler
    | urgent   -> urgent_handler
    |
    v
handler escolhido
  { selected_route, route_description, route_actions }
    v
END
```
