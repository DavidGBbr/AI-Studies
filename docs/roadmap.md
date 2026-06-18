# Roadmap de Estudos em IA

Este roadmap organiza os estudos em branches independentes. Cada branch deve resolver um problema pequeno dentro do dominio de assistente de estudos.

## Conjunto inicial

| Ordem | Branch | Projeto | Conceitos principais | Status |
| --- | --- | --- | --- | --- |
| 1 | `structured-output` | Gerador de plano de estudos | Pydantic, validacao, JSON estruturado | Planejado |
| 2 | `tool-calling` | Assistente com calculadora | Tools, execucao deterministica, seguranca basica | Planejado |
| 3 | `langchain-basic` | Explicador de topicos | PromptTemplate, ChatModel, chain, parser | Planejado |
| 4 | `embeddings-basic` | Buscador semantico de frases | Embeddings, similaridade de cosseno, ranking | Planejado |
| 5 | `rag-basic` | Pergunte para minhas anotacoes | Loaders, chunking, vector store, retrieval | Planejado |
| 6 | `langgraph-basic` | Classificador e roteador de duvidas | State, nodes, edges, conditional edges | Planejado |

## Conjunto complementar

| Ordem | Branch | Projeto | Conceitos principais | Status |
| --- | --- | --- | --- | --- |
| 7 | `memory-basic` | Assistente que lembra preferencias | Memoria local, persistencia, injecao no prompt | Planejado |
| 8 | `agents-basic` | Agente de estudos | Planejamento, tools, execucao multi-step | Planejado |
| 9 | `mcp-basic` | MCP de notas locais | Tools, resources, prompts, server, client, host, stdio | Planejado |
| 10 | `evals-basic` | Avaliador de respostas RAG | Evals, metricas simples, regressao de prompts | Planejado |
| 11 | `ai-dlc-basic` | Mini fluxo AI-DLC para flashcards | Spec, aceite, design, testes, AI review | Planejado |

## Criterios de pronto por branch

- O projeto roda localmente com um comando documentado.
- O README explica objetivo, conceitos, fluxo e proximos passos.
- O codigo privilegia clareza em vez de arquitetura pesada.
- Os exemplos demonstram o conceito principal sem depender de infraestrutura complexa.
- Quando houver LLM externa, existe fallback documentado ou `.env.example`.
- O aprendizado da branch fica registrado no README ou em `docs/`.

## Escopo especifico de `mcp-basic`

O projeto `mcp-basic` deve continuar simples, mas precisa mostrar os blocos centrais do MCP:

- **Tools**: acoes executaveis, como `create_note`, `list_notes`, `read_note` e `delete_note`.
- **Resources**: conteudos expostos para leitura, como notas em Markdown ou um indice de notas.
- **Prompts**: templates reutilizaveis, como `summarize_note` ou `create_flashcards_from_note`.
- **MCP Server**: processo que expoe tools, resources e prompts.
- **MCP Client**: codigo ou configuracao que se conecta ao server e invoca capacidades.
- **MCP Host**: aplicacao que usa o client para disponibilizar o MCP ao usuario ou agente.

Para manter o escopo basico, a branch pode implementar um server local via stdio e documentar o papel do host/client com um exemplo minimo de configuracao ou script.

## Decisao tecnica inicial

Preferir Python nos primeiros estudos porque o roteiro usa Pydantic, LangChain, LangGraph, embeddings e MCP com exemplos naturalmente simples em Python.

Excecoes podem existir quando o topico fizer mais sentido em TypeScript, mas a branch deve justificar essa escolha no README.
