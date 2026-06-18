# AI Study

Repositorio de estudos praticos em IA aplicada ao desenvolvimento de software.

A branch `main` funciona como indice, roadmap e padrao de trabalho. Cada branch de estudo deve conter um projeto pequeno, isolado e bem documentado sobre um topico especifico.

## Como este repositorio esta organizado

- `main`: documentacao central, roteiro e padroes.
- `structured-output`: gerador de plano de estudos com JSON validado.
- `tool-calling`: assistente com ferramentas simples de calculo.
- `langchain-basic`: explicacao de topicos com chain simples.
- `embeddings-basic`: buscador semantico de frases.
- `rag-basic`: perguntas sobre anotacoes locais.
- `langgraph-basic`: fluxo com classificacao e roteamento.
- `memory-basic`: assistente com memoria local.
- `agents-basic`: agente de estudos com tools.
- `mcp-basic`: MCP server de notas locais cobrindo tools, resources, prompts, server, client e host.
- `evals-basic`: avaliador simples de respostas RAG.
- `ai-dlc-basic`: mini ciclo AI-DLC aplicado a uma feature.

## Ordem recomendada

1. `structured-output`
2. `tool-calling`
3. `langchain-basic`
4. `embeddings-basic`
5. `rag-basic`
6. `langgraph-basic`
7. `memory-basic`
8. `agents-basic`
9. `mcp-basic`
10. `evals-basic`
11. `ai-dlc-basic`

## Padrao de cada branch

Cada branch deve ter:

- Projeto minimo executavel.
- README proprio com objetivo, conceitos, fluxo, como rodar e aprendizados.
- Codigo simples, focado no topico da branch.
- Explicacoes detalhadas nos pontos relevantes.
- Testes ou exemplos automatizados quando fizer sentido.
- Documentos AI-DLC proporcionais ao tamanho do estudo.

## Tema unificador

Todos os projetos devem girar em torno de um mesmo dominio: assistente de estudos.

Isso deixa a evolucao entre branches mais clara:

- Structured output gera planos de estudo.
- Tool calling executa calculos auxiliares.
- LangChain monta chains simples.
- Embeddings encontra topicos semelhantes.
- RAG responde usando anotacoes.
- LangGraph orquestra fluxos com estado.
- Memory salva preferencias.
- Agents combina ferramentas.
- MCP expoe notas locais como tools, resources e prompts.
- Evals mede qualidade.
- AI-DLC documenta o ciclo completo.

## Documentacao

- `roteiro-estudos-ia.md`: roteiro original de estudos.
- `docs/roadmap.md`: plano de branches e projetos.
- `docs/branch-workflow.md`: como criar e evoluir cada branch.
- `docs/branch-template.md`: template de README para branches.
- `aidlc-docs/`: estado e planejamento AI-DLC deste repositorio.
