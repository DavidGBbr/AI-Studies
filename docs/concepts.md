# MCP Concepts

## Resources

Resources sao dados ou contexto que o host pode disponibilizar para o modelo por meio de uma URI.

Eles podem ser documentos reais, mas nao precisam ser. Nesta branch, os resources sao pequenos textos educacionais:

- Para que serve a aplicacao.
- O que e MCP.
- Diferenca entre resources, tools e prompts.
- Papel de server, client e host.

Resources sao uma boa escolha quando a pergunta principal e: "qual contexto o modelo precisa ler?"

## Tools

Tools sao funcoes chamaveis pelo modelo.

Use tools quando existe uma entrada, uma execucao e uma saida estruturada:

- Recomendar qual capability MCP usar para um cenario.
- Consultar uma API.
- Criar um arquivo.
- Calcular algo.

Nesta branch, as tools sao seguras e didaticas: elas apenas retornam explicacoes estruturadas.

## Prompts

Prompts sao templates reutilizaveis de instrucao.

Use prompts quando uma tarefa recorrente precisa de uma forma padronizada:

- Estudar um topico MCP.
- Comparar capabilities.
- Revisar entendimento.

Prompts nao executam a tarefa sozinhos. Eles entregam uma instrucao que o host/modelo pode usar.

## Server, Client and Host

| Papel | Responsabilidade | Neste projeto |
| --- | --- | --- |
| MCP Server | Expoe resources, tools e prompts. | `mcp_study_server.server` |
| MCP Client | Conecta no server e chama capabilities. | `mcp_study_server.client_demo` |
| MCP Host | Aplicacao usada pelo usuario/agente que embute o client. | Claude Desktop, Cursor ou outro host configurado |

O server nao conversa diretamente com o modelo. Ele expoe capacidades. O host e o client fazem a ponte entre o modelo e o server.

## Transporte stdio

O transporte `stdio` roda o server como processo local e troca mensagens pela entrada e saida padrao.

Esse modo e bom para estudo porque:

- Nao exige servidor HTTP.
- Funciona bem com hosts locais.
- Deixa claro que MCP e um protocolo, nao uma API REST tradicional.

## Quando usar cada bloco

| Necessidade | Bloco MCP ideal |
| --- | --- |
| Ler contexto | Resource |
| Executar acao | Tool |
| Reutilizar instrucao | Prompt |
| Expor capacidades | Server |
| Consumir capacidades | Client |
| Integrar com usuario/modelo | Host |
