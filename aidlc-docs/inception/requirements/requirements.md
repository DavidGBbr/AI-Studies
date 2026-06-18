# Requirements Analysis

## Intent

Create a repository baseline for practical AI studies using AI-DLC. The repository should use one Git branch per topic, and each branch should contain a small project that explains the main concepts of that topic.

## Functional Requirements

- The `main` branch must act as the central index and documentation hub.
- Each topic from `roteiro-estudos-ia.md` must map to one planned branch.
- Each branch must focus on one simple learning project.
- Each branch must include detailed explanations and clear run instructions.
- Branches should share a consistent documentation template.
- The study projects should use the same domain when possible: assistente de estudos.
- The `mcp-basic` branch must cover Tools, Resources, Prompts and the MCP Server, Client and Host roles.
- The `mcp-basic` branch must use `uv` with a local `.venv` for setup and execution.
- The `mcp-basic` resources should expose educational context, including the application purpose, what MCP is, MCP capabilities and MCP architecture.
- The `mcp-basic` implementation should organize MCP capabilities into dedicated `resources/`, `tools/` and `prompts/` directories.

## Non-Functional Requirements

- Keep examples small and beginner-friendly.
- Prefer clarity over architectural complexity.
- Avoid infrastructure dependencies unless the topic requires them.
- Document environment variables with `.env.example` when LLM APIs are used.
- Keep generated data and secrets out of Git.

## Constraints

- No project implementation should live on `main`.
- Branches should be created from a clean `main` baseline.
- Commits are not created automatically unless explicitly requested.

## Acceptance Criteria

- `main` contains README, roadmap and branch workflow documentation.
- AI-DLC state and audit files exist for the repository baseline.
- The recommended branch order matches the study roadmap.
- The first implementation branch can be created from `main` after the baseline is committed.
