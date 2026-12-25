"""Monta e roda o agente com modelo falso: sem chave de API e sem rede."""

import itertools
import json
import sqlite3

import pytest
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage

import agent
from tools.doc_generator import generate_documentation

CONFIG = {"configurable": {"thread_id": "teste"}}
PROCESSO = "Processo manual de 3 dias, com aprovacao por email em 5 departamentos"


class FakeModel(GenericFakeChatModel):
    bound: list = []

    def bind_tools(self, tools, **kwargs):
        self.bound = [tool.name for tool in tools]
        return self


def call_tool(name, tool_input, call_id="1"):
    return AIMessage(content="", tool_calls=[{"name": name, "args": {"__arg1": tool_input}, "id": call_id}])


def test_agent_runs_tools_and_finishes():
    roi_input = json.dumps({"horas_por_dia": 4, "custo_hora": 80, "reducao_percentual": 70})
    model = FakeModel(messages=iter([
        call_tool("analyze_bottlenecks", PROCESSO),
        call_tool("estimate_automation_roi", roi_input),
        AIMessage(content="Analise pronta"),
    ]))

    messages = agent.build_agent(model).invoke({"messages": [("user", PROCESSO)]}, CONFIG)["messages"]

    results = {m.name: json.loads(m.content) for m in messages if m.type == "tool"}
    assert results["analyze_bottlenecks"]["potencial_automacao"] == "ALTO"
    assert results["estimate_automation_roi"]["economia_por_mes"] == "R$ 4928.00"
    assert messages[-1].text == "Analise pronta"
    assert model.bound == [
        "search_knowledge_base", "analyze_bottlenecks", "generate_documentation", "estimate_automation_roi",
    ]


def test_agent_stops_at_max_iterations(monkeypatch):
    monkeypatch.setenv("MAX_ITERATIONS", "2")
    model = FakeModel(messages=(call_tool("analyze_bottlenecks", PROCESSO, str(i)) for i in itertools.count()))

    messages = agent.build_agent(model).invoke({"messages": [("user", PROCESSO)]}, CONFIG)["messages"]

    assert sum(m.type == "tool" for m in messages) == 2


def test_terminal_conversation_is_saved(monkeypatch, tmp_path, capsys):
    db = tmp_path / "memory.db"
    monkeypatch.setattr("memory.conversation.DB_PATH", str(db))
    model = FakeModel(messages=iter([call_tool("analyze_bottlenecks", PROCESSO), AIMessage(content="Analise pronta")]))
    monkeypatch.setattr(agent, "get_llm", lambda: model)
    typed = iter([PROCESSO, "sair"])
    monkeypatch.setattr("builtins.input", lambda _: next(typed))

    agent.run_agent()

    assert "Agente: Analise pronta" in capsys.readouterr().out
    assert sqlite3.connect(db).execute("SELECT input, output FROM conversas").fetchall() == [
        (PROCESSO, "Analise pronta")
    ]


def written_files(folder):
    return [path for path in folder.rglob("*") if path.is_file()]


@pytest.mark.parametrize("name", [
    "Contas a pagar/receber", "Compras\\Estoque", 'a:b*c?d"e<f>g|h', "linha 1\nlinha 2", "../../fora", "..", "???", "",
])
def test_documentation_accepts_any_process_name(name, monkeypatch, tmp_path):
    workdir = tmp_path / "a" / "b"
    workdir.mkdir(parents=True)
    monkeypatch.chdir(workdir)

    generate_documentation(json.dumps({"processo": name}))

    [path] = written_files(tmp_path)
    assert path.parent == workdir / "output"
    assert not set(path.name) & set('\\/:*?"<>|\n')
    assert path.read_text(encoding="utf-8").startswith(f"# Documentacao de Processo — {name}\n")


@pytest.mark.parametrize("first, second", [
    ("Contas a pagar/receber", "Contas a pagar receber"),
    ("Onboarding de clientes da loja do centro", "Onboarding de clientes da loja do shopping"),
    ("Compras_Estoque", "Compras Estoque"),
    ("???", "***"),
])
def test_different_processes_get_different_files(first, second, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)

    generate_documentation(json.dumps({"processo": first}))
    generate_documentation(json.dumps({"processo": second}))

    assert len(written_files(tmp_path)) == 2
