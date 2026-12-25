"""
LangChain Agent — Automacao Inteligente de Processos
Agente com tools customizadas para analise de processos corporativos.
"""

import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware
from langchain_anthropic import ChatAnthropic
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()  # antes dos imports locais: eles leem DB_PATH ao carregar

from tools.knowledge_base import search_knowledge_base
from tools.bottleneck_analyzer import analyze_bottlenecks
from tools.doc_generator import generate_documentation
from tools.roi_estimator import estimate_automation_roi
from memory.conversation import ConversationStore

SYSTEM_PROMPT = """Voce e um especialista em analise e automacao de processos corporativos.
Seu papel e entender o processo descrito pelo usuario, identificar gargalos,
sugerir automacoes e gerar documentacao tecnica."""


def get_llm():
    provider = os.getenv("LLM_PROVIDER", "anthropic")
    if provider == "anthropic":
        return ChatAnthropic(
            model=os.getenv("MODEL_NAME", "claude-sonnet-4-6"),
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            max_tokens=4096,
        )
    return ChatOpenAI(
        model=os.getenv("MODEL_NAME", "gpt-4o"),
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def build_tools():
    return [
        Tool(
            name="search_knowledge_base",
            func=search_knowledge_base,
            description="Busca processos similares ja documentados na base de conhecimento. "
                        "Input: descricao do processo em texto livre.",
        ),
        Tool(
            name="analyze_bottlenecks",
            func=analyze_bottlenecks,
            description="Analisa um processo e identifica os principais gargalos e ineficiencias. "
                        "Input: descricao detalhada do processo.",
        ),
        Tool(
            name="generate_documentation",
            func=generate_documentation,
            description="Gera documentacao tecnica estruturada de um processo em Markdown. "
                        "Input: JSON com 'processo' (nome curto), 'gargalos' (lista de textos) "
                        "e 'sugestoes' (lista de textos).",
        ),
        Tool(
            name="estimate_automation_roi",
            func=estimate_automation_roi,
            description="Estima o ROI de automatizar um processo. "
                        "Input: JSON com 'horas_por_dia', 'custo_hora', 'reducao_percentual' "
                        "e 'custo_implementacao' (em reais; sem ele, assume 5000).",
        ),
    ]


def build_agent(llm):
    return create_agent(
        llm,
        tools=build_tools(),
        system_prompt=SYSTEM_PROMPT,
        middleware=[ModelCallLimitMiddleware(run_limit=int(os.getenv("MAX_ITERATIONS", 10)))],
        checkpointer=InMemorySaver(),
    )


def run_agent():
    agent = build_agent(get_llm())
    store = ConversationStore()
    verbose = os.getenv("VERBOSE", "true").lower() == "true"
    config = {"configurable": {"thread_id": "sessao"}}
    seen = 0

    print("\n=== LangChain Agent — Analise de Processos ===")
    print("Digite 'sair' para encerrar.\n")

    while True:
        user_input = input("Voce: ").strip()
        if user_input.lower() in ("sair", "exit", "quit"):
            print("Encerrando. Ate logo!")
            break
        if not user_input:
            continue

        messages = agent.invoke({"messages": [("user", user_input)]}, config)["messages"]
        if verbose:
            for message in messages[seen:]:
                for call in getattr(message, "tool_calls", []):
                    print(f"[ferramenta] {call['name']}: {call['args']}")
        seen = len(messages)

        output = messages[-1].text
        store.save(user_input, output)
        print(f"\nAgente: {output}\n")


if __name__ == "__main__":
    run_agent()
