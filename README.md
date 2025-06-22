# Multi-Agent Researcher

Um sistema de pesquisa multi-agente alimentado por CrewAI que orquestra quatro agentes especializados -- Researcher, Analyst, Writer e Critic -- em um pipeline sequencial para produzir relatórios de pesquisa abrangentes sobre qualquer tema.

## Por que Multi-Agente ao Invés de Agente Único?

Uma única chamada de LLM pode responder a uma pergunta, mas não consegue conduzir uma pesquisa aprofundada. Pesquisas complexas exigem habilidades cognitivas distintas: encontrar informações, analisar padrões, sintetizar uma narrativa e revisar a qualidade. Uma abordagem de agente único mistura tudo isso em um único prompt, o que degrada a qualidade conforme o escopo da tarefa cresce. Arquiteturas multi-agente decompõem o problema em papéis especializados, onde cada agente foca no que faz de melhor. A passagem sequencial entre agentes imita uma equipe real de pesquisa e produz resultados mais completos, melhor estruturados e mais criticamente revisados do que qualquer chamada única pode alcançar.

## Arquitetura

```mermaid
graph LR
    Topic[Research Topic] --> R[Researcher]
    R -->|research brief| A[Analyst]
    A -->|analysis report| W[Writer]
    W -->|draft report| C[Critic]
    C -->|final report| Output[Formatted Report]

    subgraph Tools
        S[Search Tool]
        Sc[Web Scraper]
        F[File Writer]
    end

    R --- S
    R --- Sc
    Output --- F
```

**Fluxo de dados:** Um tópico entra no pipeline e é entregue ao agente Researcher, que coleta informações usando ferramentas de busca e scraping. O resumo bruto da pesquisa passa para o Analyst, que identifica padrões, tendências e lacunas. O Writer transforma a análise em um relatório estruturado com resumo executivo, descobertas e recomendações. Por fim, o Critic revisa o relatório quanto à precisão, completude e clareza, produzindo a saída final polida.

## Decisões de Arquitetura

**CrewAI ao invés de LangGraph puro.** CrewAI fornece abstrações de alto nível para papéis de agentes, definições de tarefas e orquestração de processos. Construir o mesmo pipeline com LangGraph exigiria definir manualmente máquinas de estado, gerenciar protocolos de comunicação entre agentes e lidar com roteamento de tarefas -- toda uma infraestrutura que o CrewAI fornece pronta para uso. Para um workflow sequencial de quatro agentes, o modelo declarativo do CrewAI é o nível certo de abstração.

**Processo sequencial ao invés de hierárquico.** CrewAI suporta tanto processos sequenciais quanto hierárquicos (delegados por um gerente). O sequencial foi escolhido porque o workflow de pesquisa tem uma dependência linear natural: não é possível analisar o que não foi pesquisado, e não é possível escrever sobre o que não foi analisado. Um processo hierárquico adiciona um agente gerente que roteia tarefas dinamicamente, o que introduz overhead sem benefício quando a ordem das tarefas é predeterminada.

**Quatro agentes especificamente.** Os quatro papéis mapeiam fases distintas do processo de pesquisa:
1. **Researcher** -- coleta de informações (amplitude)
2. **Analyst** -- reconhecimento de padrões e extração de insights (profundidade)
3. **Writer** -- construção de narrativa e formatação (síntese)
4. **Critic** -- garantia de qualidade e correção de erros (revisão)

Menos agentes misturariam responsabilidades (por exemplo, unir análise e escrita reduz a qualidade de ambos). Mais agentes adicionariam latência e custo sem melhoria proporcional de qualidade para tarefas gerais de pesquisa.

## Design de Agentes

Cada agente é configurado com o padrão `role/goal/backstory` do CrewAI:

| Agente | Papel | Objetivo | Ferramentas |
|--------|-------|----------|-------------|
| Researcher | Senior Research Analyst | Encontrar informações abrangentes, precisas e atualizadas | Search, Web Scraper |
| Analyst | Data Analyst | Identificar padrões, tendências e principais conclusões | Nenhuma |
| Writer | Technical Writer | Criar relatórios bem estruturados e envolventes | Nenhuma |
| Critic | Quality Reviewer | Revisar e melhorar quanto à precisão e completude | Nenhuma |

**Estratégia de atribuição de ferramentas:** Apenas o Researcher recebe ferramentas externas (busca, scraping) porque é o único agente que precisa coletar novas informações. O Analyst, Writer e Critic operam sobre a saída das tarefas anteriores -- dar-lhes ferramentas de busca incentivaria a coleta de informações redundantes ou contraditórias e aumentaria o custo.

## Trade-offs

- **Processamento sequencial é lento mas garante qualidade.** Cada agente espera o anterior concluir. Um pipeline de quatro agentes significa no mínimo quatro chamadas seriais de LLM, frequentemente com múltiplas rodadas de uso de ferramentas para o Researcher. O tempo total de execução é tipicamente de 30-120 segundos dependendo da complexidade do tema. Os ganhos de qualidade da especialização e revisão justificam essa latência para tarefas de pesquisa.
- **Quatro agentes significa aproximadamente quatro vezes o custo de API.** Cada invocação de agente consome tokens de entrada e saída. O Researcher é o mais caro devido às iterações de uso de ferramentas. Para casos sensíveis a custo, é possível pular o Critic ou unir Analyst e Writer, mas a qualidade diminuirá.
- **Confiabilidade das ferramentas.** Ferramentas de busca web e scraping podem falhar, retornar dados desatualizados ou atingir limites de taxa. O MockSearchTool usado em desenvolvimento retorna resultados determinísticos; a implantação em produção exigiria tratamento robusto de erros e estratégias de fallback para APIs de busca reais (por exemplo, Tavily).
- **Sem memória persistente.** Cada execução de pesquisa começa do zero. Não há mecanismo para construir sobre pesquisas anteriores ou evitar re-coletar informações sobre temas relacionados. Adicionar um vector store para memória de pesquisa seria uma extensão natural.

## O que Aprendi

- **Orquestração com CrewAI:** O modelo declarativo do framework (agentes + tarefas + processo) facilita a definição de workflows multi-agente, mas entender o modelo de execução -- como tarefas se encadeiam, como o contexto se propaga e como resultados de ferramentas são formatados -- requer leitura cuidadosa do código-fonte.
- **Design de papéis de agentes:** O campo `backstory` não é cosmético. Ele influencia significativamente o comportamento do agente. Um backstory bem elaborado que descreve a expertise e o estilo de trabalho do agente produz resultados mensuravelmente melhores do que uma descrição genérica.
- **Cadeias de dependência de tarefas:** A ordem das tarefas e a explicitude dos campos `expected_output` afetam diretamente quão bem cada agente entende seu papel no pipeline. Saídas esperadas vagas levam a comportamento desfocado do agente.
- **Gerenciamento de custos:** Sistemas multi-agente multiplicam os custos de API. Durante o desenvolvimento, usar ferramentas mock e modelos menores (`gpt-4o-mini`) mantém os custos gerenciáveis enquanto ainda valida a estrutura do pipeline.

## Configuração

```bash
cd multi-agent-researcher
uv sync --dev

cp .env.example .env
# Edit .env and add your OPENAI_API_KEY and optionally TAVILY_API_KEY
```

## Uso

### Pesquisar um tópico

```bash
researcher research --topic "The future of AI agents"
```

### Usar um arquivo de configuração

```bash
researcher research --config research_config.yml
```

### Listar agentes disponíveis

```bash
researcher list-agents
```

### Docker

```bash
docker-compose up
```

## Desenvolvimento

```bash
uv sync --dev
uv run pytest --cov=src -v
uv run ruff check .
uv run ruff format .
uv run mypy src/
```

## Configuração de Variáveis

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `OPENAI_API_KEY` | - | Chave de API da OpenAI (obrigatória) |
| `OPENAI_BASE_URL` | `None` | URL base customizada compatível com a API da OpenAI |
| `TAVILY_API_KEY` | - | Chave de API do Tavily para busca web (opcional) |
| `DEFAULT_MODEL` | `gpt-4o-mini` | Modelo LLM padrão para todos os agentes |
| `MAX_ITERATIONS` | `10` | Máximo de iterações por agente |
| `OUTPUT_DIR` | `./output` | Diretório para relatórios salvos |

## Licença

MIT
