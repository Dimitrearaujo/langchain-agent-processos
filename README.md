# LangChain Agent: Automação Inteligente de Processos

[![CI](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml/badge.svg)](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-1.x-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Um **agente de IA para análise de processos corporativos**, feito com LangChain e Python. Você descreve o processo no terminal, em português, e o modelo decide quais ferramentas chamar para apontar gargalos, calcular o ROI da automação e gerar a documentação.

## Quick Start

```bash
git clone https://github.com/Dimitrearaujo/langchain-agent-processos.git
cd langchain-agent-processos
pip install -r requirements.txt
cp .env.example .env  # configure sua API key
python agent.py
```

## O que ele faz

- Conversa no terminal e lembra do que foi dito durante a sessão
- Usa quatro ferramentas próprias: análise de gargalos, cálculo de ROI, geração de documentação em Markdown e busca por palavra-chave em processos já cadastrados
- Mostra no terminal cada ferramenta chamada e o que foi enviado a ela
- Grava cada pergunta e resposta em SQLite
- Para sozinho no limite de chamadas ao modelo por pergunta (`MAX_ITERATIONS`)

## Limites

- A memória dura uma sessão. As conversas ficam gravadas no SQLite, mas o agente não as lê de volta quando reabre.
- A base de processos começa vazia e o agente não escreve nela. Para cadastrar, chame `save_process()` de `tools/knowledge_base.py`.
- Os gargalos vêm de regras de palavras em português. Uma descrição em inglês não aciona as regras.
- O ROI considera 22 dias úteis por mês e, se você não informar o custo de implementação, assume R$ 5.000.
- As conversas de teste foram feitas com Claude. O caminho da OpenAI está no código, mas ainda não foi testado em conversa.

## Arquitetura

### Stack

- **LangChain 1.x**: agente com `create_agent` e chamada de ferramenta nativa do modelo
- **Anthropic Claude ou OpenAI**: modelo configurável no `.env`
- **SQLite**: registro das conversas e base de processos
- **Python 3.11+**

### Fluxo

```
Usuário descreve o processo
        |
O modelo decide qual ferramenta chamar
        |
Ferramentas executadas conforme necessário:
  - search_knowledge_base()    busca processos parecidos
  - analyze_bottlenecks()      identifica gargalos
  - generate_documentation()   gera o .md em output/
  - estimate_automation_roi()  calcula o ROI
        |
O modelo lê os resultados e responde
        |
Pergunta e resposta gravadas em SQLite
```

## Estrutura

```
langchain-agent-processos/
├── agent.py                   # agente e conversa no terminal
├── tools/
│   ├── knowledge_base.py      # busca por palavra-chave (SQLite)
│   ├── bottleneck_analyzer.py # regras que identificam gargalos
│   ├── doc_generator.py       # documentação em Markdown
│   └── roi_estimator.py       # cálculo de ROI
├── memory/
│   └── conversation.py        # registro das conversas (SQLite)
├── tests/
│   └── test_agent.py          # agente com modelo falso, sem chave
├── .github/workflows/ci.yml
├── .env.example
├── requirements.txt
└── README.md
```

As pastas `data/` (banco) e `output/` (documentação) são criadas quando o agente roda.

## Exemplo de uso

Saída real, com `MODEL_NAME=claude-haiku-4-5`. Só as linhas `[ferramenta]` foram cortadas, onde aparece `[...]`.

```
Voce: Processo de compras manual, por email, 4 horas por dia a R$ 80 a hora. Automatizar reduz 70% e a implementacao custa R$ 20000. Qual o payback e o ROI em 12 meses? Responda curto.
[ferramenta] estimate_automation_roi: {'__arg1': '{"horas_por_dia": 4, "custo_hora": 80, "reducao_percentual": 70, "custo_implementacao": 20000}'}

Agente: **Resultado:**
- **Payback:** 4,1 meses
- **ROI em 12 meses:** 196%
- **Economia anual:** R$ 59.136

**Conclusão:** Altamente viável. A implementação se paga em pouco mais de 4 meses e gera retorno de quase 3x o investimento no primeiro ano. Recomenda-se implementar.

Voce: Agora gere a documentacao desse processo com os gargalos e sugestoes.
[ferramenta] analyze_bottlenecks: {'__arg1': 'Processo de compras manual por email: recebimento de requisições, busca de fornecedores, troca de  [...]
[ferramenta] generate_documentation: {'__arg1': '{"processo": "Compras Manual por Email", "gargalos": ["Tempo elevado - 4 horas/dia gastas em at [...]

Agente: **Documentação gerada com sucesso!**

A documentação estruturada em Markdown foi criada com:

**Gargalos identificados:**
1. **Tempo elevado** - 4h/dia em atividades manuais repetitivas
2. **Processo manual** - Requisições sem padronização via email
3. **Ferramenta legada** - Email como sistema de gestão

**Sugestões de melhoria:**
1. Automatizar etapas em paralelo (múltiplas requisições simultâneas)
2. Implementar workflow com n8n/RPA (extração automática de dados)
3. Integração via API REST (conexão com fornecedores e ERP)

O arquivo está pronto em `./output/compras_manual_por_email_2026-12-25.md`
```

## Configuração

```env
# .env.example
LLM_PROVIDER=anthropic          # anthropic | openai
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
MODEL_NAME=claude-sonnet-4-6    # ou gpt-4o
DB_PATH=./data/memory.db
MAX_ITERATIONS=10               # chamadas ao modelo por pergunta
VERBOSE=true                    # mostra as ferramentas chamadas
```

## Testes

```bash
pip install pytest
python -m pytest
```

O teste monta o agente com um modelo falso, executa as ferramentas e confere a resposta e a conversa gravada. Não precisa de chave de API e roda no CI a cada push na branch principal.

## Requisitos

- Python 3.11+
- API key da Anthropic (Claude) ou da OpenAI
- Cerca de 150 MB de disco para as dependências

## Licença

MIT

---

<details>
<summary>🇺🇸 English</summary>

# LangChain Agent: Intelligent Process Automation

[![CI](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml/badge.svg)](https://github.com/Dimitrearaujo/langchain-agent-processos/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-1.x-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

An **AI agent for analyzing corporate processes**, built with LangChain and Python. You describe the process in the terminal, in Portuguese, and the model decides which tools to call to find bottlenecks, calculate the automation ROI and generate the documentation.

## Quick Start

```bash
git clone https://github.com/Dimitrearaujo/langchain-agent-processos.git
cd langchain-agent-processos
pip install -r requirements.txt
cp .env.example .env  # configure your API key
python agent.py
```

## What it does

- Chats in the terminal and remembers what was said during the session
- Uses four custom tools: bottleneck analysis, ROI calculation, Markdown documentation and keyword search over registered processes
- Prints every tool call and the input sent to it
- Saves each question and answer to SQLite
- Stops by itself at the limit of model calls per question (`MAX_ITERATIONS`)

## Limits

- Memory lasts one session. Conversations are saved to SQLite, but the agent does not read them back when it restarts.
- The process base starts empty and the agent does not write to it. To add a process, call `save_process()` from `tools/knowledge_base.py`.
- Bottlenecks come from Portuguese keyword rules. A description in English does not trigger them.
- ROI assumes 22 working days per month and, if you do not give an implementation cost, R$ 5,000.
- Test conversations ran on Claude. The OpenAI path is in the code but has not been tested in a conversation yet.

## Architecture

### Stack

- **LangChain 1.x**: agent built with `create_agent` and the model's native tool calling
- **Anthropic Claude or OpenAI**: model set in `.env`
- **SQLite**: conversation log and process base
- **Python 3.11+**

### Flow

```
User describes the process
        |
The model decides which tool to call
        |
Tools executed as needed:
  - search_knowledge_base()    finds similar processes
  - analyze_bottlenecks()      identifies bottlenecks
  - generate_documentation()   writes the .md to output/
  - estimate_automation_roi()  calculates the ROI
        |
The model reads the results and answers
        |
Question and answer saved to SQLite
```

## Structure

```
langchain-agent-processos/
├── agent.py                   # agent and terminal chat
├── tools/
│   ├── knowledge_base.py      # keyword search (SQLite)
│   ├── bottleneck_analyzer.py # rules that identify bottlenecks
│   ├── doc_generator.py       # Markdown documentation
│   └── roi_estimator.py       # ROI calculation
├── memory/
│   └── conversation.py        # conversation log (SQLite)
├── tests/
│   └── test_agent.py          # agent with a fake model, no key
├── .github/workflows/ci.yml
├── .env.example
├── requirements.txt
└── README.md
```

The `data/` (database) and `output/` (documentation) folders are created when the agent runs.

## Usage example

Real output, in Portuguese, with `MODEL_NAME=claude-haiku-4-5`. Only the `[ferramenta]` (tool) lines were cut, where `[...]` appears.

```
Voce: Processo de compras manual, por email, 4 horas por dia a R$ 80 a hora. Automatizar reduz 70% e a implementacao custa R$ 20000. Qual o payback e o ROI em 12 meses? Responda curto.
[ferramenta] estimate_automation_roi: {'__arg1': '{"horas_por_dia": 4, "custo_hora": 80, "reducao_percentual": 70, "custo_implementacao": 20000}'}

Agente: **Resultado:**
- **Payback:** 4,1 meses
- **ROI em 12 meses:** 196%
- **Economia anual:** R$ 59.136

**Conclusão:** Altamente viável. A implementação se paga em pouco mais de 4 meses e gera retorno de quase 3x o investimento no primeiro ano. Recomenda-se implementar.

Voce: Agora gere a documentacao desse processo com os gargalos e sugestoes.
[ferramenta] analyze_bottlenecks: {'__arg1': 'Processo de compras manual por email: recebimento de requisições, busca de fornecedores, troca de  [...]
[ferramenta] generate_documentation: {'__arg1': '{"processo": "Compras Manual por Email", "gargalos": ["Tempo elevado - 4 horas/dia gastas em at [...]

Agente: **Documentação gerada com sucesso!**

A documentação estruturada em Markdown foi criada com:

**Gargalos identificados:**
1. **Tempo elevado** - 4h/dia em atividades manuais repetitivas
2. **Processo manual** - Requisições sem padronização via email
3. **Ferramenta legada** - Email como sistema de gestão

**Sugestões de melhoria:**
1. Automatizar etapas em paralelo (múltiplas requisições simultâneas)
2. Implementar workflow com n8n/RPA (extração automática de dados)
3. Integração via API REST (conexão com fornecedores e ERP)

O arquivo está pronto em `./output/compras_manual_por_email_2026-12-25.md`
```

## Configuration

```env
# .env.example
LLM_PROVIDER=anthropic          # anthropic | openai
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
MODEL_NAME=claude-sonnet-4-6    # or gpt-4o
DB_PATH=./data/memory.db
MAX_ITERATIONS=10               # model calls per question
VERBOSE=true                    # prints the tool calls
```

## Tests

```bash
pip install pytest
python -m pytest
```

The test builds the agent with a fake model, runs the tools and checks the answer and the saved conversation. It needs no API key and runs in CI on every push to the main branch.

## Requirements

- Python 3.11+
- Anthropic (Claude) or OpenAI API key
- About 150 MB of disk for the dependencies

## License

MIT

</details>

---

**Feito por [Dimitre Araujo](https://github.com/Dimitrearaujo), CD Tech**
Junho de 2026, atualizado em dezembro de 2026 para o LangChain 1.x
