# LangGraph Basic

## Objetivo

Esta branch estuda os fundamentos do LangGraph usando um LLM local via Ollama para analisar e rotear tarefas no dominio de assistente de estudos.

O foco nao e criar um agente complexo. O foco e entender como um fluxo com estado funciona quando ele precisa decidir qual caminho seguir.

## Projeto

O usuario informa uma tarefa em texto livre, por exemplo:

```text
Preciso estudar LangGraph hoje
```

O grafo chama um modelo local no Ollama para analisar a tarefa e retornar uma saida estruturada com categoria, motivo, recomendacao e proximo passo.

A categoria deve ser uma destas:

```text
study | work | personal | urgent
```

Depois, uma conditional edge envia o estado para um node especifico. Esses nomes sao internos do grafo:

```text
study_handler | work_handler | personal_handler | urgent_handler
```

Cada handler representa uma rota de produto. Em vez de mostrar `study_handler` para o usuario, ele adiciona campos mais claros como `selected_route`, `route_description` e `route_actions`. A recomendacao principal vem do LLM, nao de regras fixas por palavra-chave.

## Conceitos

- State: objeto compartilhado que acompanha a execucao do grafo.
- Node: funcao que recebe o state atual e devolve atualizacoes parciais.
- Edge: ligacao fixa entre dois nodes.
- Conditional edge: ligacao dinamica que escolhe o proximo node com base no state.
- Structured output: contrato que obriga o LLM a retornar campos previsiveis.
- Ollama: runtime local usado para rodar o modelo sem API externa.
- START e END: marcadores especiais que indicam entrada e saida do grafo.
- Compile: etapa que transforma a definicao do grafo em um objeto executavel.
- Invoke: chamada que executa o grafo com um state inicial.

Veja uma explicacao mais detalhada em `docs/concepts.md`.

## Guia do codigo

### State

O state define quais informacoes podem circular pelo grafo. Ele comeca com `task` e vai recebendo os campos que o LLM e os handlers produzem.

Referencia: [`src/langgraph_basic/graph.py:12-20`](src/langgraph_basic/graph.py#L12-L20)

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

### Node com LLM local

O node `analyze_task` usa um analisador criado com Ollama. Esse analisador chama o modelo local e retorna uma saida estruturada.

Referencia: [`src/langgraph_basic/graph.py:52-63`](src/langgraph_basic/graph.py#L52-L63)

```python
llm = ChatOllama(
    model=model or os.getenv("OLLAMA_MODEL", "llama3.1:8b"),
    base_url=base_url or os.getenv("OLLAMA_BASE_URL"),
    temperature=0,
)
structured_llm = llm.with_structured_output(TaskAnalysis)
```

### Structured output

O schema `TaskAnalysis` obriga o LLM a devolver campos que o grafo consegue usar de forma previsivel.

Referencia: [`src/langgraph_basic/graph.py:23-38`](src/langgraph_basic/graph.py#L23-L38)

```python
class TaskAnalysis(BaseModel):
    category: Category
    reason: str
    recommendation: str
    next_step: str
```

### Edge fixa

As edges fixas representam partes do fluxo que sempre acontecem na mesma ordem.

Referencia: [`src/langgraph_basic/graph.py:172-173`](src/langgraph_basic/graph.py#L172-L173)

```python
builder.add_edge(START, "normalize_task")
builder.add_edge("normalize_task", "analyze_task")
```

### Conditional edge

Depois que o LLM preenche `category`, a conditional edge envia o estado para o node interno correto.

Referencia: [`src/langgraph_basic/graph.py:174-183`](src/langgraph_basic/graph.py#L174-L183)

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

### Handler como rota de produto

O handler nao precisa devolver o nome tecnico do node. Ele pode representar o que aconteceria em um produto real quando aquela rota e escolhida.

Referencia: [`src/langgraph_basic/graph.py:109-118`](src/langgraph_basic/graph.py#L109-L118)

```python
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
```

### CLI

A CLI transforma argumentos do terminal em uma chamada para `run_task`.

Referencia: [`src/langgraph_basic/__main__.py:26-27`](src/langgraph_basic/__main__.py#L26-L27)

```python
result = run_task(" ".join(args.task), model=args.model, base_url=args.base_url)
print(json.dumps(result, ensure_ascii=True, indent=2))
```

### LangGraph Studio

O Studio precisa de um objeto de grafo compilado. Esse arquivo exporta `graph` para o `langgraph.json`.

Referencia: [`src/langgraph_basic/studio.py`](src/langgraph_basic/studio.py)

```python
from langgraph_basic.graph import build_graph


graph = build_graph()
```

Referencia: [`langgraph.json`](langgraph.json)

```json
{
  "dependencies": ["."],
  "graphs": {
    "task_router": "./src/langgraph_basic/studio.py:graph"
  },
  "env": ".env.example"
}
```

## Fluxo

```text
START
  -> normalize_task
  -> analyze_task_with_ollama
  -> conditional_edge
     -> study_handler
     -> work_handler
     -> personal_handler
     -> urgent_handler
  -> END
```

## Como rodar

Crie o ambiente virtual local com `uv`:

```bash
uv venv
```

Instale as dependencias do projeto:

```bash
uv sync --extra dev
```

Instale e prepare o modelo local no Ollama:

```bash
ollama pull llama3.1:8b
```

Se quiser usar outro modelo, defina `OLLAMA_MODEL` ou passe `--model` na CLI.

Execute um exemplo pela linha de comando:

```bash
uv run python -m langgraph_basic "Preciso estudar LangGraph hoje"
```

## Visualizar no LangGraph Studio

O LangGraph Studio ajuda a enxergar a decisao passo a passo. Ele mostra cada node executado, o state antes/depois e qual rota a conditional edge escolheu.

Suba o servidor local:

```bash
PYTHONUTF8=1 uv run langgraph dev
```

O comando imprime uma URL do Studio no terminal. Abra essa URL e selecione o grafo `task_router`.

Use este input para testar:

```json
{
  "task": "Preciso estudar LangGraph hoje"
}
```

O caminho esperado para essa entrada e:

```text
START
  -> normalize_task
  -> analyze_task
  -> route_by_category
  -> study_handler
  -> END
```

Para uma tarefa urgente, por exemplo:

```json
{
  "task": "Tenho prazo vencendo hoje e preciso revisar a apresentacao do cliente"
}
```

O Studio deve mostrar a conditional edge escolhendo `urgent_handler` quando o LLM classificar a tarefa como `urgent`.

Se o navegador bloquear conexao local, rode com tunnel:

```bash
PYTHONUTF8=1 uv run langgraph dev --tunnel
```

O `PYTHONUTF8=1` evita erro de encoding em terminais Windows ao imprimir a saida do CLI do LangGraph.

## Exemplo de uso

Entrada:

```text
Preciso estudar LangGraph hoje
```

Saida resumida:

```json
{
  "task": "Preciso estudar LangGraph hoje",
  "category": "study",
  "classification_reason": "A tarefa pede uma sessao de estudo sobre LangGraph.",
  "selected_route": "Fluxo de estudo",
  "route_description": "Transforma a tarefa em uma sessao de aprendizado com pratica e revisao.",
  "route_actions": [
    "separar um bloco de estudo",
    "executar um exemplo pequeno",
    "registrar aprendizados e possiveis flashcards"
  ],
  "recommendation": "Reserve um bloco para estudar os conceitos centrais e executar o exemplo.",
  "next_step": "Leia docs/concepts.md e rode a CLI com outras tarefas."
}
```

## Estrutura do codigo

```text
langgraph.json
src/langgraph_basic/
  __main__.py
  graph.py
  studio.py
tests/
  test_graph.py
docs/
  concepts.md
aidlc-docs/
  inception/
  construction/
```

## Decisoes tecnicas

- A analise usa Ollama local para evitar uma classificacao fixa por palavras-chave.
- O node `analyze_task` usa structured output para manter o retorno do LLM previsivel.
- O exemplo usa LangGraph real, nao uma simulacao manual de grafo, para estudar a API principal da biblioteca.
- Os testes injetam um analisador fake para validar o grafo sem depender de um servidor Ollama rodando.
- A branch mantem um unico grafo pequeno para nao misturar LangGraph com topicos futuros como agents, memory ou RAG.

## Testes

```bash
uv run pytest
```

## O que aprendi

- LangGraph modela fluxos como grafos de nodes conectados por edges.
- O state e a unidade central de comunicacao entre os nodes.
- Conditional edges permitem roteamento dinamico sem transformar todos os nodes em if/else encadeado.
- Um LLM pode decidir a categoria semanticamente, enquanto o grafo continua controlando o fluxo.
- O grafo precisa ser compilado antes de ser executado.

## Proximos passos

- Adicionar memoria em outra branch para lembrar preferencias do usuario.
- Comparar este fluxo com uma chain linear simples do LangChain.
- Adicionar retry/fallback controlado para quando o modelo local nao estiver disponivel.
