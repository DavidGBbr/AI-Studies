# AI-DLC Audit Log

## Initial Request

**Timestamp**: 2026-06-18T13:38:15Z
**User Input**: "Usando AI-DLC vamos trabalhar neste repositório onde cada branch consiste em um projeto simples e básico que aborda os pontos principais daquele tópico com explicações detalhadas e bem documentadas, pode seguir como base o @C:\Users\Davi\Desktop\projects\personal\ai-study\roteiro-estudos-ia.md "
**AI Response**: "Mapped the workspace, read the study roadmap, initialized Git on main, and prepared a repository baseline following a minimal AI-DLC flow."
**Context**: Repository setup and workflow planning

---

## Workspace Detection

**Timestamp**: 2026-06-18T13:38:15Z
**Finding**: Workspace had AI-DLC rule files and the study roadmap, but no Git repository and no main documentation baseline.
**Action**: Initialized Git with `main` as the default branch and prepared documentation artifacts.

---

## Requirements Analysis

**Timestamp**: 2026-06-18T13:38:15Z
**Requirement Summary**: Keep `main` as the study index and create one branch per topic, where each branch contains a small, basic, well-documented project aligned with `roteiro-estudos-ia.md`.
**Depth**: Minimal, because this stage prepares repository structure rather than a production application.

---

## Scope Update - MCP Basic

**Timestamp**: 2026-06-18T13:43:09Z
**User Input**: "quanto ao projeto de mcp, podemos abordar também resources/prompts/tools, mcp server/host/client também"
**AI Response**: "Updated the roadmap, branch workflow, README and AI-DLC requirements to include Tools, Resources, Prompts and MCP Server, Client and Host in the `mcp-basic` branch scope."
**Context**: Requirements refinement for the MCP study branch

---

## Branch Implementation - LangGraph Basic

**Timestamp**: 2026-06-18
**User Input**: "Usando AI-DLC vamos criar a branch langgraph-basic conforme documentado, lembrando que e um projeto de estudos entao temos que abordar explicacoes dos topicos que envolvem a tecnologia, como por exemplo: state, node, edge, conditional edge e tudo mais"
**AI Response**: "Created branch `langgraph-basic`, implemented a small LangGraph task classifier/router, documented the core concepts, added AI-DLC artifacts, created/synced the local uv environment and verified with tests and CLI."
**Context**: Study branch implementation with standard AI-DLC depth

---

## Scope Update - LangGraph Basic with Ollama

**Timestamp**: 2026-06-18
**User Input**: "esta com fluxo muito fixo bem longe do que temos da realidade, vamos usar ollama como llm local para evitar esses tipos de logicas fixas"
**AI Response**: "Replaced deterministic keyword classification with an Ollama-backed LangGraph node using structured output, kept conditional routing, updated docs and verified with uv tests plus a real local Ollama CLI run."
**Context**: Refinement from deterministic demo to local LLM-based routing

---
