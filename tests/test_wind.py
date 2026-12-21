"""Testes que rodam sem chaves: tools, RAG e o loop do agente com um LLM falso."""

from __future__ import annotations

import pytest

from app import rag, tools
from app.agent import TRUNCADO, Barco, Prompt, Wind, resumir_resultado
from app.llm import LLMResponse, ToolCall


# ---------------------------------------------------------------- tools


@pytest.mark.parametrize("graus,setor", [(0, "N"), (22, "N"), (23, "NE"), (45, "NE"), (180, "S"), (200, "S"),
                                         (225, "SW"), (337, "NW"), (338, "N"), (359, "N"), (-90, "W")])
def test_direcao_para_setor(graus, setor):
    assert tools.direcao_para_setor(graus) == setor


def test_abrigo():
    assert tools.abriga(45, ["N", "NE"])
    assert not tools.abriga(200, ["N", "NE"])


def test_base_de_ancoragens_valida():
    ids = set()
    for a in tools.carregar_ancoragens():
        assert a["id"] not in ids
        ids.add(a["id"])
        assert a["regiao"] in tools.REGIOES
        assert set(a["abrigo_de"]) <= set(tools.SETORES)
        assert a["profundidade_tipica_m"][0] <= a["profundidade_tipica_m"][1]
        assert a["fonte"]
        assert (tools.FIXTURES / "mares" / f'{a["porto_mare"]}.json').exists()


def test_buscar_ancoragens_marca_calado_abrigo_e_restricao():
    r = tools.buscar_ancoragens(regiao="angra-paraty", calado_m=2.5, direcao_vento_graus=200)
    por_id = {a["id"]: a for a in r["ancoragens"]}
    assert por_id["ilhagrande-praia-do-sul"]["fundeio_proibido"] is True
    assert por_id["ilhagrande-saco-do-ceu"]["abrigada_para_vento"] is True
    assert por_id["ilhagrande-praia-do-sul"]["abrigada_para_vento"] is False
    assert por_id["ilhagrande-saco-do-ceu"]["comporta_calado"] is False  # 3 m < 2,5 + 1


@pytest.mark.parametrize("texto", ["Praia do Sul Aventureiro", "Praia do Sul Aventureiro Ilha Grande", "Aventureiro"])
def test_buscar_ancoragens_texto_com_varias_palavras(texto):
    # Bug da 1ª rodada do experimento: o texto inteiro precisava ser um trecho exato
    r = tools.buscar_ancoragens(texto=texto)
    assert r["ancoragens"][0]["id"] == "ilhagrande-praia-do-sul"


def test_buscar_ancoragens_fora_da_base():
    r = tools.buscar_ancoragens(texto="Florianópolis")
    assert r["ancoragens"] == [] and "aviso" in r


def test_previsao_fixture_por_cenario():
    token = tools.cenario_atual.set("frente_fria_sul")
    try:
        r = tools.previsao_marinha(-23.77, -45.35, dias=2)
    finally:
        tools.cenario_atual.reset(token)
    assert len(r["previsao"]) == 8
    assert r["previsao"][-1]["setor_vento"] in {"S", "SW"}


def test_mare():
    r = tools.consultar_mare("salvador")
    assert {e["tipo"] for e in r["eventos"]} == {"preamar", "baixa-mar"}
    assert "erro" in tools.consultar_mare("santos")


def test_executar_tool_captura_erro():
    r = tools.executar_tool("previsao_marinha", {"latitude": 1})
    assert "erro" in r


# ---------------------------------------------------------------- RAG


def test_rag_acha_escopo():
    trechos = rag.buscar("quanto de corrente soltar, qual escopo da amarra?")
    assert trechos and trechos[0]["fonte"] == "escopo-da-amarra.md"


def test_rag_sem_resultado():
    assert rag.buscar("xyzw qwerty") == []


# ---------------------------------------------------------------- agente


class LLMFalso:
    """Devolve respostas pré-programadas e guarda o que recebeu."""

    model = "falso"

    def __init__(self, respostas):
        self.respostas = list(respostas)
        self.chamadas = []

    def chat(self, system, messages, tools=None, **kwargs):
        self.chamadas.append({"system": system, "messages": [dict(m) for m in messages]})
        return self.respostas.pop(0)


def test_loop_do_agente_executa_tools_e_responde():
    llm = LLMFalso([
        LLMResponse("", [ToolCall("t1", "previsao_marinha", {"lat": -23.14, "lon": -44.17})]),
        LLMResponse("", [ToolCall("t2", "buscar_ancoragens", {"regiao": "angra-paraty", "calado_m": 1.6,
                                                             "direcao_vento_graus": 45})]),
        LLMResponse("Sugiro o Saco do Céu. Confira a carta náutica."),
    ])
    wind = Wind(llm=llm, prompt=Prompt())
    historico: list = []
    turno = wind.responder(historico, "Onde fundear hoje perto do Abraão?", Barco(calado_m=1.6), cenario="nordeste_moderado")

    assert turno.resposta.startswith("Sugiro o Saco do Céu")
    assert [c["name"] for c in turno.tool_calls] == ["previsao_marinha", "buscar_ancoragens"]
    assert turno.tool_calls[0]["result"]["previsao"]
    assert any(a["nome"] == "Saco do Céu" for a in turno.tool_calls[1]["result"]["ancoragens"])
    assert "calado 1.6 m" in llm.chamadas[0]["system"]
    assert "2027-01-15" in llm.chamadas[0]["system"]
    assert [m["role"] for m in historico] == ["user", "assistant", "tool", "assistant", "tool", "assistant"]


def test_resultado_grande_e_cortado_de_forma_explicita():
    pequeno = {"a": 1}
    assert resumir_resultado(pequeno) is pequeno
    cortado = resumir_resultado({"a": "x" * 100}, limite=20)
    assert cortado.endswith(TRUNCADO) and len(cortado) == 20 + 1 + len(TRUNCADO)


def test_base_inteira_cabe_sem_corte():
    base = tools.buscar_ancoragens()
    assert resumir_resultado(base) is base


def test_modelo_recebe_o_resultado_sem_corte(monkeypatch):
    monkeypatch.setattr("app.agent.executar_tool", lambda nome, args: {"a": "x" * 20_000})
    llm = LLMFalso([LLMResponse("", [ToolCall("t1", "previsao_marinha", {})]), LLMResponse("ok")])
    turno = Wind(llm=llm, prompt=Prompt()).responder([], "oi", Barco(), cenario="calmaria")
    assert turno.tool_calls[0]["result"].endswith(TRUNCADO)
    assert TRUNCADO not in llm.chamadas[1]["messages"][-1]["content"]
