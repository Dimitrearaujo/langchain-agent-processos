# LangChain Agent — Automação Inteligente de Processos

[![CI](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml/badge.svg)](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![LangChain](https://img.shields.io/badge/LangChain-0.2%2B-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Um **agente de IA para análise e automação de processos corporativos** usando LangChain + Python. Integra LLMs (Claude/GPT-4o) com ferramentas customizadas para identificar gargalos, sugerir melhorias e gerar documentação automaticamente.

## Quick Start

```bash
git clone https://github.com/Dimitrearaujo/langchain-agent-processos.git
cd langchain-agent-processos
pip install -r requirements.txt
cp .env.example .env  # configure sua API key
python agent.py
```

## O que você vai ter

- Agente conversacional que analisa processos de negócio em linguagem natural
- Tools customizadas: busca em base de conhecimento, geracao de documentacao, analise de SLA
- Memoria persistente de conversas via SQLite
- Busca por palavra-chave para consultar processos ja documentados
- Output estruturado em JSON e Markdown
- Pronto para integrar com APIs internas via REST

## Arquitetura

### Stack

- **LangChain** — orquestracao do agente e chains
- **OpenAI / Anthropic Claude** — LLM base (configuravel via .env)
- **SQLite** — memoria persistente e base de conhecimento local
- **FastAPI** — endpoint REST opcional para integrar com outros sistemas
- **Python 3.10+** — runtime principal

### Fluxo

```
Usuario descreve o processo
        |
Agente analisa com LLM (LangChain ReAct)
        |
Tools executadas conforme necessario:
  - search_knowledge_base()   <- busca processos similares
  - analyze_bottlenecks()     <- identifica gargalos
  - generate_documentation()  <- gera doc tecnica
  - estimate_automation_roi() <- calcula ROI estimado
        |
Resposta estruturada + sugestoes de automacao
        |
Salva resultado em SQLite + exporta .md
```

## Estrutura

```
langchain-agent-processos/
├── agent.py                  <- Agente principal (ReAct + tools)
├── tools/
│   ├── knowledge_base.py     <- Busca por palavra-chave em processos documentados
│   ├── bottleneck_analyzer.py <- Identifica gargalos e ineficiencias
│   ├── doc_generator.py      <- Gera documentacao tecnica automatica
│   └── roi_estimator.py      <- Calcula ROI de automacao
├── memory/
│   ├── conversation.py       <- Historico de conversas (SQLite)
│   └── process_store.py      <- Base de processos analisados
├── api/
│   └── server.py             <- FastAPI endpoint (opcional)
├── data/
│   └── sample_processes/     <- Exemplos de processos para testar
├── .env.example              <- Template de configuracao
├── requirements.txt
└── README.md
```

## Exemplo de Uso

Voce descreve o processo:
> "Nosso processo de onboarding de clientes leva 3 dias e envolve 5 departamentos. O maior gargalo e a aprovacao de credito que leva 24h."

O agente responde:
```
Analise concluida para: Onboarding de Clientes

Gargalos identificados:
  1. Aprovacao de credito manual (24h) — potencial de automacao: ALTO
  2. Notificacoes entre departamentos (manual) — automacao via webhook
  3. Preenchimento de cadastro duplicado — unificar formulario

Sugestao de automacao:
  - Regras de credito automaticas para perfis de baixo risco (70% dos casos)
  - n8n workflow para notificacoes automaticas entre departamentos
  - Formulario unico com pre-preenchimento via API

ROI estimado:
  - Reducao de 24h -> 4h no processo
  - Economia: ~R$12.000/mes em horas operacionais

Documentacao gerada em: output/onboarding_analise_2026-06-22.md
```

## Configuracao

```env
# .env.example
LLM_PROVIDER=anthropic          # anthropic | openai
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
MODEL_NAME=claude-sonnet-4-6    # ou gpt-4o
DB_PATH=./data/memory.db
MAX_ITERATIONS=10
VERBOSE=true
```

## Casos de Uso

- Analise de processos de RH, financeiro, TI e operacoes
- Geracao automatica de documentacao tecnica (BPMN textual)
- Identificacao de oportunidades de automacao com ROI estimado
- Base de conhecimento conversacional para times de processo

## Requisitos

- Python 3.10+
- API key da Anthropic (Claude) ou OpenAI
- 50MB de espaco em disco

## Licenca

MIT — use livremente em producao.

---

<details>
<summary>🇺🇸 English</summary>

# LangChain Agent — Intelligent Process Automation

[![CI](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml/badge.svg)](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![LangChain](https://img.shields.io/badge/LangChain-0.2%2B-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

An **AI agent for analyzing and automating corporate processes** using LangChain + Python. Integrates LLMs (Claude/GPT-4o) with custom tools to identify bottlenecks, suggest improvements and generate documentation automatically.

## Quick Start

```bash
git clone https://github.com/Dimitrearaujo/langchain-agent-processos.git
cd langchain-agent-processos
pip install -r requirements.txt
cp .env.example .env  # configure your API key
python agent.py
```

## What you get

- Conversational agent that analyzes business processes in natural language
- Custom tools: knowledge base search, documentation generation, SLA analysis
- Persistent conversation memory via SQLite
- Keyword search to query already documented processes
- Structured output in JSON and Markdown
- Ready to integrate with internal APIs via REST

## Architecture

### Stack

- **LangChain** — agent orchestration and chains
- **OpenAI / Anthropic Claude** — base LLM (configurable via .env)
- **SQLite** — persistent memory and local knowledge base
- **FastAPI** — optional REST endpoint to integrate with other systems
- **Python 3.10+** — main runtime

### Flow

```
User describes the process
        |
Agent analyzes with LLM (LangChain ReAct)
        |
Tools executed as needed:
  - search_knowledge_base()   <- finds similar processes
  - analyze_bottlenecks()     <- identifies bottlenecks
  - generate_documentation()  <- generates technical docs
  - estimate_automation_roi() <- calculates estimated ROI
        |
Structured response + automation suggestions
        |
Saves result to SQLite + exports .md
```

## Structure

```
langchain-agent-processos/
├── agent.py                  <- Main agent (ReAct + tools)
├── tools/
│   ├── knowledge_base.py     <- Keyword search over documented processes
│   ├── bottleneck_analyzer.py <- Identifies bottlenecks and inefficiencies
│   ├── doc_generator.py      <- Generates automatic technical documentation
│   └── roi_estimator.py      <- Calculates automation ROI
├── memory/
│   ├── conversation.py       <- Conversation history (SQLite)
│   └── process_store.py      <- Store of analyzed processes
├── api/
│   └── server.py             <- FastAPI endpoint (optional)
├── data/
│   └── sample_processes/     <- Sample processes for testing
├── .env.example              <- Configuration template
├── requirements.txt
└── README.md
```

## Usage Example

You describe the process:
> "Our client onboarding process takes 3 days and involves 5 departments. The biggest bottleneck is credit approval, which takes 24h."

The agent responds:
```
Analysis completed for: Client Onboarding

Bottlenecks identified:
  1. Manual credit approval (24h) — automation potential: HIGH
  2. Notifications between departments (manual) — automate via webhook
  3. Duplicate registration form filling — unify the form

Automation suggestions:
  - Automatic credit rules for low-risk profiles (70% of cases)
  - n8n workflow for automatic notifications between departments
  - Single form with pre-filled data via API

Estimated ROI:
  - Reduction from 24h -> 4h in the process
  - Savings: ~$2,400/month in operational hours

Documentation generated at: output/onboarding_analysis_2026-06-22.md
```

## Configuration

```env
# .env.example
LLM_PROVIDER=anthropic          # anthropic | openai
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
MODEL_NAME=claude-sonnet-4-6    # or gpt-4o
DB_PATH=./data/memory.db
MAX_ITERATIONS=10
VERBOSE=true
```

## Use Cases

- Analysis of HR, finance, IT and operations processes
- Automatic generation of technical documentation (textual BPMN)
- Identification of automation opportunities with estimated ROI
- Conversational knowledge base for process teams

## Requirements

- Python 3.10+
- Anthropic (Claude) or OpenAI API key
- 50MB of disk space

## License

MIT — use freely in production.

</details>

---

**Feito por [Dimitre Araujo](https://github.com/Dimitrearaujo) — CD Tech**
Junho 2026 | v1.0
