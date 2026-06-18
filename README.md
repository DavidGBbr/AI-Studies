# MCP Basic

Projeto simples para estudar Model Context Protocol com um MCP server educacional.

Esta branch nao tenta criar uma aplicacao grande. Ela mostra, de forma pequena e executavel, como um server MCP expoe contexto e capacidades para um host de IA.

## Objetivo

Entender os blocos principais do MCP:

- **Resources**: contexto que o client/host pode ler, como explicacoes sobre a aplicacao e sobre MCP.
- **Tools**: funcoes que o modelo pode chamar para obter uma resposta estruturada ou executar uma acao controlada.
- **Prompts**: templates reutilizaveis para guiar tarefas comuns.
- **Server**: processo que expoe resources, tools e prompts.
- **Client**: codigo que se conecta ao server usando o protocolo MCP.
- **Host**: aplicacao final que usa o client, como Claude Desktop, Cursor ou um app proprio.

## Projeto

O projeto implementa um **MCP Study Server**.

Ele expoe materiais de estudo sobre MCP por meio de resources, tools e prompts:

- Resources explicam para que serve a aplicacao, o que e MCP e quando usar cada capability.
- Tools retornam conceitos e recomendacoes em formato estruturado.
- Prompts ajudam a estudar, revisar e comparar conceitos MCP.
- Um client demonstrativo conecta no server via `stdio` e chama as capabilities.

## Resources

Resources sao dados/contexto enderecaveis por URI. Eles nao precisam ser arquivos do usuario. Neste projeto, eles sao pequenos documentos de estudo que o host pode oferecer ao modelo.

| Resource | O que representa |
| --- | --- |
| `mcp-study://app/purpose` | Para que serve esta aplicacao de estudo. |
| `mcp-study://concepts/mcp` | Explicacao curta sobre o que e MCP. |
| `mcp-study://concepts/capabilities` | Diferenca entre resources, tools e prompts. |
| `mcp-study://concepts/architecture` | Papel de server, client e host. |
| `mcp-study://examples/study-flow` | Exemplo de fluxo de estudo usando MCP. |

## Tools

Tools sao funcoes que o modelo pode chamar. Neste projeto, elas nao alteram estado; elas retornam dados estruturados para manter o exemplo seguro e didatico.

| Tool | O que faz |
| --- | --- |
| `list_study_topics` | Lista os topicos MCP disponiveis para estudo. |
| `explain_concept` | Retorna explicacao estruturada de um conceito MCP. |
| `recommend_capability` | Recomenda usar resource, tool ou prompt conforme um cenario. |

## Prompts

Prompts sao templates nomeados. Eles ajudam o host/modelo a executar tarefas recorrentes com uma instrucao padronizada.

| Prompt | O que gera |
| --- | --- |
| `study_mcp_topic` | Prompt para estudar um topico MCP passo a passo. |
| `compare_mcp_capabilities` | Prompt para comparar resources, tools e prompts. |
| `review_mcp_understanding` | Prompt para revisar entendimento com perguntas. |

## Fluxo

```text
MCP Host
  -> MCP Client
  -> transporte stdio
  -> MCP Study Server
  -> resources/tools/prompts
  -> contexto de estudo sobre MCP
```

## Setup com uv e venv

Crie o ambiente virtual:

```bash
uv venv
```

Instale as dependencias no ambiente:

```bash
uv pip install -e .[dev]
```

No Windows, se quiser ativar manualmente:

```bash
.venv\Scripts\activate
```

## Como rodar

Rode o server MCP local:

```bash
uv run python -m mcp_study_server.server
```

Rode o client demonstrativo:

```bash
uv run python -m mcp_study_server.client_demo
```

Rode os testes:

```bash
uv run pytest
```

## MCP Inspector

O MCP Inspector e a forma mais facil de testar o server de maneira interativa durante o desenvolvimento.

Com o ambiente configurado, rode:

```bash
uv run mcp dev src/mcp_study_server/server.py
```

O terminal deve mostrar logs e uma URL do Inspector. Abra essa URL no navegador.

Ela costuma ter este formato:

```text
http://localhost:6274/?MCP_PROXY_AUTH_TOKEN=...
```

No Inspector, conecte no server e valide:

| Tipo | Itens esperados |
| --- | --- |
| Resources | `mcp-study://app/purpose`, `mcp-study://concepts/mcp`, `mcp-study://concepts/capabilities`, `mcp-study://concepts/architecture`, `mcp-study://examples/study-flow` |
| Tools | `list_study_topics`, `explain_concept`, `recommend_capability` |
| Prompts | `study_mcp_topic`, `compare_mcp_capabilities`, `review_mcp_understanding` |

Se o Inspector abrir, mas o server falhar, valide primeiro o client demonstrativo:

```bash
uv run python -m mcp_study_server.client_demo
```

Se o client demo funcionar, o server esta correto e o problema provavelmente esta no comando ou na sessao do Inspector.

## Exemplo de Host

Em um host compativel com MCP, a configuracao aponta para o comando que inicia o server:

```json
{
  "mcpServers": {
    "mcp-study": {
      "command": "uv",
      "args": ["run", "python", "-m", "mcp_study_server.server"]
    }
  }
}
```

## Estrutura do codigo

```text
src/mcp_study_server/
  resources/        # documentos expostos como MCP resources
  tools/            # funcoes expostas como MCP tools
  prompts/          # templates expostos como MCP prompts
  server.py         # composicao do MCP server
  client_demo.py    # MCP client usando stdio
tests/
  test_study_content.py
docs/
  concepts.md
```

## Decisoes tecnicas

- O projeto usa `uv` e `.venv` para padronizar instalacao e execucao.
- O transporte inicial e `stdio` porque e o caminho mais simples para MCP local.
- Resources sao usados como documentos de contexto sobre MCP e sobre a aplicacao.
- Tools retornam dados estruturados para demonstrar chamadas controladas.
- Prompts mostram como empacotar instrucoes recorrentes para o host/modelo.
- O server usa `FastMCP`, a API de alto nivel do SDK Python.

## O que aprendi

- Resources sao contexto legivel pelo host/modelo, nao necessariamente documentos externos.
- Tools sao chamadas quando o modelo precisa executar uma funcao com parametros.
- Prompts sao atalhos reutilizaveis para tarefas comuns.
- Server, client e host sao papeis diferentes no ecossistema MCP.

## Proximos passos

- Adicionar um resource template para exemplos por linguagem.
- Adicionar uma tool que gere um quiz simples sobre MCP.
- Criar um host CLI minimo para demonstrar o papel de host fora do Claude Desktop.
- Comparar `stdio` com transporte HTTP/SSE.
