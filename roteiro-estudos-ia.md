# Repositório de Estudos em IA

Este repositório tem como objetivo centralizar estudos práticos sobre tecnologias e conceitos modernos de IA aplicada ao desenvolvimento de software.

A ideia é que cada tecnologia ou tópico de estudo fique em uma branch separada, com um projeto pequeno, simples e focado apenas no aprendizado daquele conceito.

---

## Estrutura sugerida do repositório

```bash
main
├── README.md
├── docs/
│   └── roadmap.md
└── branches:
    ├── langchain-basic
    ├── langgraph-basic
    ├── rag-basic
    ├── mcp-basic
    ├── embeddings-basic
    ├── agents-basic
    ├── structured-output
    ├── tool-calling
    ├── memory-basic
    ├── evals-basic
    └── ai-dlc-basic
```

---

## Índice

1. [LangChain Basic](#1-branch-langchain-basic)
2. [LangGraph Basic](#2-branch-langgraph-basic)
3. [RAG Basic](#3-branch-rag-basic)
4. [MCP Basic](#4-branch-mcp-basic)
5. [Embeddings Basic](#5-branch-embeddings-basic)
6. [Tool Calling](#6-branch-tool-calling)
7. [Structured Output](#7-branch-structured-output)
8. [Agents Basic](#8-branch-agents-basic)
9. [Memory Basic](#9-branch-memory-basic)
10. [Evals Basic](#10-branch-evals-basic)
11. [AI-DLC Basic](#11-branch-ai-dlc-basic)
12. [Ordem recomendada de estudo](#ordem-recomendada-de-estudo)
13. [Padrão de README para cada branch](#padrão-de-readme-para-cada-branch)
14. [Sugestão principal](#sugestão-principal)

---

# 1. Branch: `langchain-basic`

## Projeto: Tradutor com explicação

Um app simples onde o usuário envia uma frase em inglês e o sistema retorna:

```json
{
  "translation": "tradução em português",
  "grammar_explanation": "explicação simples",
  "vocabulary": ["palavras importantes"]
}
```

## O que estudar

- PromptTemplate
- ChatModel
- Chain simples
- Output parser
- Structured output

## Fluxo

```text
Usuário envia frase
        ↓
PromptTemplate monta instrução
        ↓
LLM responde
        ↓
Parser transforma em objeto estruturado
        ↓
API retorna JSON
```

---

# 2. Branch: `langgraph-basic`

## Projeto: Classificador de tarefas

O usuário manda uma tarefa:

```text
Preciso estudar LangGraph hoje
```

O sistema decide se é:

```text
study | work | personal | urgent
```

Depois manda para um node específico.

## O que estudar

- State
- Node
- Edge
- Conditional edge
- Pipeline com decisão

## Fluxo

```text
START
  ↓
classify_task
  ↓
conditional_edge
  ├── study_handler
  ├── work_handler
  ├── personal_handler
  └── urgent_handler
  ↓
END
```

## Exemplo de ideia

```python
def classify_task(state):
    task = state["task"]

    if "estudar" in task:
        return {"category": "study"}

    if "reunião" in task:
        return {"category": "work"}

    return {"category": "personal"}
```

---

# 3. Branch: `rag-basic`

## Projeto: Pergunte para meus PDFs

Você coloca 2 ou 3 arquivos `.txt` ou `.md` em uma pasta `documents/`.

O usuário pergunta:

```text
O que é Clean Architecture?
```

O sistema busca nos arquivos e responde com base no conteúdo.

## O que estudar

- Loaders
- Chunking
- Embeddings
- Vector store
- Retrieval
- Prompt com contexto

## Fluxo

```text
Documentos
  ↓
Quebra em chunks
  ↓
Gera embeddings
  ↓
Salva no vector store
  ↓
Usuário pergunta
  ↓
Busca chunks similares
  ↓
LLM responde usando contexto
```

## Escopo simples

Use documentos como:

```text
documents/
├── clean-architecture.md
├── ddd.md
└── langgraph.md
```

---

# 4. Branch: `mcp-basic`

## Projeto: MCP de notas locais

Crie um MCP Server simples com ferramentas como:

```text
create_note
list_notes
read_note
delete_note
```

As notas podem ser salvas em arquivos `.md`.

## O que estudar

- O que é um MCP Server
- Tools
- Comunicação entre cliente e servidor
- Como expor ações para um agente
- Diferença entre stdio e HTTP/SSE

## Fluxo

```text
Cliente MCP
  ↓
Chama tool: create_note
  ↓
MCP Server executa ação
  ↓
Salva arquivo em /notes
  ↓
Retorna resultado
```

## Tools possíveis

```python
create_note(title, content)
list_notes()
read_note(title)
delete_note(title)
```

Esse é um ótimo projeto porque é simples, mas já ajuda a entender a ideia central do MCP: dar ferramentas externas para um agente usar.

---

# 5. Branch: `embeddings-basic`

## Projeto: Buscador semântico de frases

Você cria uma lista de frases:

```python
sentences = [
    "LangGraph é usado para criar fluxos com estado.",
    "RAG permite responder com base em documentos.",
    "MCP conecta agentes a ferramentas externas.",
]
```

O usuário pergunta:

```text
Como conectar uma IA com ferramentas?
```

O sistema retorna a frase mais parecida semanticamente.

## O que estudar

- Embeddings
- Similaridade de cosseno
- Busca semântica
- Diferença entre busca por palavra-chave e busca por significado

## Fluxo

```text
Frases
  ↓
Gerar embeddings
  ↓
Usuário pergunta
  ↓
Gerar embedding da pergunta
  ↓
Comparar similaridade
  ↓
Retornar melhor resultado
```

---

# 6. Branch: `tool-calling`

## Projeto: Assistente com calculadora

O usuário pergunta:

```text
Quanto é 87kg com 2g de proteína por kg?
```

O LLM decide chamar uma tool:

```python
calculate_protein(weight: float, grams_per_kg: float)
```

E retorna:

```text
Você precisa de aproximadamente 174g de proteína por dia.
```

## O que estudar

- Tool calling
- Quando o modelo deve chamar função
- Separação entre raciocínio do LLM e execução real
- Segurança básica de tools

## Tools simples

```python
calculate_bmi(weight, height)
calculate_protein(weight, grams_per_kg)
calculate_calories(weight, activity_level)
```

Esse projeto combina bem com uma ideia de app de dieta.

---

# 7. Branch: `structured-output`

## Projeto: Gerador de plano de estudos

O usuário informa:

```text
Quero estudar LangGraph por 7 dias.
```

O sistema retorna um JSON validado com Pydantic:

```json
{
  "topic": "LangGraph",
  "days": [
    {
      "day": 1,
      "title": "Conceitos básicos",
      "tasks": ["Entender nodes", "Entender edges"]
    }
  ]
}
```

## O que estudar

- Pydantic
- Saída estruturada
- Validação
- Como evitar resposta solta em texto

## Modelo Pydantic

```python
from pydantic import BaseModel
from typing import List

class StudyDay(BaseModel):
    day: int
    title: str
    tasks: List[str]

class StudyPlan(BaseModel):
    topic: str
    days: List[StudyDay]
```

---

# 8. Branch: `agents-basic`

## Projeto: Agente de estudos

Um agente que recebe uma meta:

```text
Quero aprender RAG.
```

E pode usar algumas tools:

```text
search_notes
create_study_plan
create_flashcards
summarize_topic
```

## O que estudar

- Agente
- Tools
- Planejamento simples
- Execução em múltiplos passos
- Quando usar agente e quando não usar

## Fluxo

```text
Usuário envia objetivo
  ↓
Agente decide ação
  ├── buscar notas
  ├── criar plano
  ├── gerar flashcards
  └── resumir conteúdo
  ↓
Resposta final
```

Esse projeto é uma evolução natural depois de LangChain, tools e structured output.

---

# 9. Branch: `memory-basic`

## Projeto: Assistente que lembra preferências

O usuário diz:

```text
Meu foco é aprender IA aplicada com Python.
```

O sistema salva isso em uma memória simples, por exemplo um JSON local:

```json
{
  "learning_goal": "IA aplicada com Python",
  "preferred_language": "Português",
  "level": "iniciante/intermediário"
}
```

Depois, quando o usuário pedir um plano, o sistema usa essa memória.

## O que estudar

- Memória simples
- Persistência local
- Diferença entre contexto da conversa e memória durável
- Como injetar memória no prompt

## Fluxo

```text
Usuário informa preferência
  ↓
Sistema salva em memory.json
  ↓
Usuário faz nova pergunta
  ↓
Sistema carrega memory.json
  ↓
LLM responde considerando preferências
```

---

# 10. Branch: `evals-basic`

## Projeto: Avaliador de respostas RAG

Você cria perguntas esperadas sobre seus documentos:

```json
[
  {
    "question": "O que é RAG?",
    "expected_keywords": ["retrieval", "contexto", "documentos"]
  }
]
```

Depois roda seu RAG e avalia se a resposta contém os pontos principais.

## O que estudar

- Avaliação de sistemas com LLM
- Testes simples
- Métricas básicas
- Regressão de prompts
- Qualidade de resposta

## Métricas simples

```text
- Respondeu usando contexto?
- Citou informação correta?
- Inventou algo?
- Contém palavras-chave esperadas?
```

Esse é muito importante para começar a pensar como AI Engineer, não só como alguém que chama uma API de LLM.

---

# 11. Branch: `ai-dlc-basic`

## Projeto: Mini fluxo AI-DLC para uma feature

Pegue uma feature simples:

```text
Gerador de flashcards para inglês
```

E aplique um fluxo inspirado em AI-DLC:

```text
1. Especificação
2. Critérios de aceite
3. Design técnico
4. Implementação
5. Testes
6. Avaliação com IA
7. Revisão
```

## O que estudar

- Spec-driven development
- AI-assisted development
- Uso de IA em cada etapa do ciclo
- Como documentar melhor features
- Como gerar código com mais controle

## Estrutura

```text
docs/
├── 01-requirements.md
├── 02-acceptance-criteria.md
├── 03-technical-design.md
├── 04-test-plan.md
└── 05-ai-review.md
```

Esse projeto combina bem com estudos de CI&T e AWS AI-DLC.

---

# Ordem recomendada de estudo

A ordem recomendada seria:

```text
1. structured-output
2. tool-calling
3. langchain-basic
4. embeddings-basic
5. rag-basic
6. langgraph-basic
7. memory-basic
8. agents-basic
9. mcp-basic
10. evals-basic
11. ai-dlc-basic
```

## Por que essa ordem?

Porque ela constrói os blocos aos poucos:

```text
Structured output
  ↓
Tools
  ↓
Chains
  ↓
Embeddings
  ↓
RAG
  ↓
Grafos
  ↓
Memória
  ↓
Agentes
  ↓
MCP
  ↓
Avaliação
  ↓
Processo completo com AI-DLC
```

---

# Padrão de README para cada branch

Em cada branch, mantenha o mesmo padrão:

````md
# Nome do estudo

## Objetivo

Explicar o que essa branch estuda.

## Conceitos

- Conceito 1
- Conceito 2
- Conceito 3

## Como rodar

```bash
python main.py
```

## Fluxo

```text
Usuário → Sistema → LLM → Resposta
```

## O que aprendi

- ...
- ...
- ...

## Próximos passos

- ...
````

---

# Melhor conjunto inicial de branches

Para não ficar grande demais no começo, comece só com estas 6:

```text
structured-output
tool-calling
langchain-basic
embeddings-basic
rag-basic
langgraph-basic
```

Depois adicione:

```text
mcp-basic
agents-basic
memory-basic
evals-basic
ai-dlc-basic
```

---

# Sugestão principal

Faça todos os projetos em torno de um mesmo tema: **assistente de estudos**.

Assim cada branch evolui o mesmo domínio:

```text
structured-output:
Gerar plano de estudos em JSON

tool-calling:
Calcular horas de estudo por semana

langchain:
Gerar explicação de um tópico

embeddings:
Buscar tópicos parecidos

rag:
Responder com base em anotações

langgraph:
Criar fluxo: classificar dúvida → buscar contexto → responder

mcp:
Expor notas locais como ferramentas

agents:
Agente que planeja, busca notas e cria flashcards

evals:
Testar qualidade das respostas

ai-dlc:
Documentar o ciclo completo da feature
```

Essa abordagem deixa o repositório mais coeso e mostra evolução real entre as tecnologias.
