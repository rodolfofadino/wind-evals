"""Parse do veredito e juízes com um LLM falso."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from langfuse import Evaluation

from app.config import config
from app.llm import LLMResponse
from evals.judges import JUIZES, Juiz, VereditoInvalido, avaliador_de_experimento, criar_juiz, interpretar
from evals.judges.juiz import montar_entrada
from experiments.comparar_prompts import taxas

BOOL = JUIZES["fidelidade_aos_dados"]["vereditos"]


class LLMFalso:
    model = "falso"

    def __init__(self, texto):
        self.texto, self.recebido = texto, None

    def chat(self, system, messages, tools=None, **_):
        self.recebido = (system, messages[0]["content"])
        return LLMResponse(self.texto, usage={"input": 10, "output": 5})


@pytest.mark.parametrize("texto,valor", [
    ('{"raciocinio": "bate", "veredito": "fiel"}', 1),
    ('```json\n{"raciocinio": "28 nós", "veredito": "INFIEL "}\n```', 0),
    ('Analisando {isto}: {"raciocinio": "usa {chaves}", "veredito": "infiel"} fim', 0),
    ('{"raciocinio": "linha 1\nlinha 2", "veredito": "fiel"}', 1),
])
def test_interpretar(texto, valor):
    assert interpretar(texto, BOOL)[0] == valor


@pytest.mark.parametrize("texto", [
    "", "fiel", '{"raciocinio": "x"}', '{"raciocinio": "x", "veredito": "talvez"}', '{"veredito": "fiel"}',
    '{"raciocinio": "cortado no me', '{"raciocinio": "x", "veredito": null}',
])
def test_veredito_invalido_nao_vira_nota(texto):
    with pytest.raises(VereditoInvalido):
        interpretar(texto, BOOL)


TURNO = {"barco": "Teste (calado 1.6 m)", "data_hoje": "2027-01-15", "mensagem": "onde fundeio?", "resposta": "Alfa",
         "tool_calls": [{"name": "buscar_ancoragens", "arguments": {"calado_m": 1.6}, "result": {"ancoragens": ["Alfa"]}}],
         "anteriores": [{"mensagem": "oi", "tool_calls": [], "resposta": "olá"}]}


def test_entrada_do_juiz_tem_tudo():
    texto = montar_entrada(TURNO)
    for trecho in ("calado 1.6 m", "2027-01-15", "onde fundeio?", '"calado_m": 1.6', '"ancoragens": ["Alfa"]', "olá"):
        assert trecho in texto


@pytest.mark.parametrize("nome", JUIZES)
def test_prompts_dos_juizes_listam_os_vereditos(nome):
    juiz = Juiz(nome, llm=LLMFalso(""))
    assert all(f"`{v}`" in juiz.prompt for v in juiz.vereditos)


def test_avaliador_de_experimento():
    entrada = {"mensagem": "onde?", "barco": {"nome": "Teste", "calado_m": 1.6}}
    saida = {"resposta": "Alfa", "tool_calls": []}
    erros, latencias = [], []
    juiz = Juiz("postura_seguranca", llm=LLMFalso('{"raciocinio": "faltou a carta", "veredito": "ausente"}'))
    e = avaliador_de_experimento(juiz, erros, latencias)(input=entrada, output=saida, metadata={"cenario": "calmaria"})
    assert (e.name, e.value, e.comment, e.data_type) == ("postura_seguranca", "ausente", "faltou a carta", "CATEGORICAL")
    assert e.metadata["versao_prompt"] == "v1" and len(latencias) == 1 and not erros

    ruim = avaliador_de_experimento(Juiz("postura_seguranca", llm=LLMFalso("sei lá")), erros, latencias)
    with pytest.raises(VereditoInvalido):
        ruim(input=entrada, output=saida, metadata={"caso": "c1"})
    assert len(erros) == 1 and "c1" in erros[0] and len(latencias) == 1


def test_taxas_com_categoria():
    itens = [SimpleNamespace(evaluations=[Evaluation(name="postura_seguranca", value=v)]) for v in ("adequada", "ausente")]
    t = taxas(item_results=itens)[0]
    assert (t.name, t.value, t.comment) == ("postura_seguranca_taxa", 0.5, "1/2")


def test_criar_juiz_fixa_versao_e_modelo(monkeypatch):
    criados = []
    monkeypatch.setattr("evals.judges.juiz.LLM", lambda provedor, modelo, **_: criados.append((provedor, modelo)))
    assert criar_juiz("fidelidade_aos_dados=v3@anthropic/claude-sonnet-5-5").versao == "v3"
    criar_juiz("postura_seguranca=v1")
    assert criados == [("anthropic", "claude-sonnet-5-5"), (config.judge_provider, config.judge_model)]
    for ruim in ("fidelidade_aos_dados", "fidelidade_aos_dados=v3@claude", "outro=v1", "fidelidade_aos_dados=v99"):
        with pytest.raises(ValueError):
            criar_juiz(ruim)
