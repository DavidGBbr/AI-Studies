# Workflow de Branches

Este repositorio usa uma branch por topico. A branch `main` nao deve receber implementacoes dos projetos de estudo; ela mantem apenas o mapa do repositorio.

## Ciclo para uma nova branch

1. Criar a branch a partir de `main`.
2. Aplicar o AI-DLC em profundidade minima ou padrao, conforme o tamanho do estudo.
3. Criar um projeto pequeno e executavel.
4. Documentar conceitos, fluxo e decisoes.
5. Rodar verificacoes locais.
6. Registrar aprendizados.

## Comandos sugeridos

Depois que a base de `main` estiver commitada:

```bash
git switch main
git switch -c structured-output
```

Para criar as demais branches, sempre volte para `main` antes:

```bash
git switch main
git switch -c tool-calling
```

## Estrutura sugerida de uma branch Python

```text
.
├── README.md
├── .env.example
├── pyproject.toml
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── docs/
│   └── concepts.md
└── aidlc-docs/
    ├── aidlc-state.md
    ├── audit.md
    ├── inception/
    └── construction/
```

## Profundidade AI-DLC por tipo de branch

| Branch | Profundidade recomendada | Motivo |
| --- | --- | --- |
| `structured-output` | Minima | Projeto pequeno com modelo e validacao. |
| `tool-calling` | Minima | Poucas funcoes e foco em chamadas controladas. |
| `langchain-basic` | Minima | Chain simples com parser. |
| `embeddings-basic` | Minima | Algoritmo pequeno e demonstrativo. |
| `rag-basic` | Padrao | Envolve documentos, chunks, retrieval e qualidade. |
| `langgraph-basic` | Padrao | Envolve estado e fluxo condicional. |
| `memory-basic` | Minima | Persistencia local simples. |
| `agents-basic` | Padrao | Execucao multi-step exige mais criterios. |
| `mcp-basic` | Padrao | Contratos de tools, resources, prompts e papeis server/client/host. |
| `evals-basic` | Padrao | Define criterios de qualidade e regressao. |
| `ai-dlc-basic` | Padrao | O proprio objetivo e demonstrar o ciclo completo. |

## Regra de escopo

Cada branch deve ensinar um topico principal. Se uma melhoria puxar outro topico, registre em `Proximos passos` em vez de aumentar o projeto.
