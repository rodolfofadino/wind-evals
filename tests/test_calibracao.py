"""Kappa, matriz, divisão dev/teste e rodada do juiz, sem chaves."""

from __future__ import annotations

import json
from collections import Counter
from types import SimpleNamespace

import pytest

from app.llm import LLMResponse
from evals.calibration import comum, criar_fila, gravar_referencia, rodar_juiz
from evals.calibration.concordancia import concordancia, custo_e_latencia, kappa, matriz, secao, taxas_binarias
from evals.calibration.selecionar import dividir, um_por_conversa
from evals.judges import Juiz

# Exemplo clássico: 20 sim/sim, 5 sim/não, 10 não/sim, 15 não/não -> po = 0,7, pe = 0,5, kappa = 0,4
CLASSICO = [(1, 1)] * 20 + [(1, 0)] * 5 + [(0, 1)] * 10 + [(0, 0)] * 15


def test_metricas_no_caso_classico():
    assert concordancia(CLASSICO) == 0.7
    assert kappa(CLASSICO) == pytest.approx(0.4)
    assert taxas_binarias(CLASSICO) == (0.8, 0.6)
    assert matriz(CLASSICO, [1, 0]) == [[20, 5], [10, 15]]


def test_kappa_nos_extremos():
    assert kappa([("a", "a"), ("b", "b"), ("c", "c")]) == 1
    assert kappa([(1, 0), (0, 1)]) == -1
    assert kappa([(1, 1)] * 9 + [(0, 1)]) == 0  # juiz que aprova tudo: 90% de concordância, kappa zero
    assert kappa([(1, 1)] * 5) is None and kappa([]) is None
    assert taxas_binarias([(1, 1)]) == (1, None)


def _turnos(n=100, personas=10, por_sessao=3):
    return [{"trace_id": f"t{i:03}-{k}", "session_id": f"s{i:03}", "persona": f"p{i % personas}"}
            for i in range(n) for k in range(por_sessao)]


def test_divisao_estavel_estratificada_e_sem_vazamento():
    unicos = um_por_conversa(_turnos(), seed=42)
    assert len(unicos) == 100 and unicos == um_por_conversa(_turnos()[::-1], seed=42)
    itens = dividir(unicos[:50], seed=42)
    assert itens == dividir(unicos[:50][::-1], seed=42)
    assert Counter(i["conjunto"] for i in itens) == {"dev": 30, "teste": 20}
    assert all(sum(i["persona"] == f"p{p}" and i["conjunto"] == "teste" for i in itens) == 2 for p in range(10))
    assert len({i["session_id"] for i in itens}) == 50


def test_secao_do_relatorio():
    linhas = [{"trace_id": f"t{i}", "persona": "p", "valor": v, "raciocinio": "motivo", "erro": None} for i, v in enumerate([1, 0, 1])]
    linhas.append({"trace_id": "t3", "persona": "p", "valor": None, "raciocinio": None, "erro": "VereditoInvalido"})
    humanos = {f"t{i}": {"valor": v, "comentario": "obs"} for i, v in enumerate([1, 0, 0, 1])}
    texto = secao("fidelidade_aos_dados", "dev", linhas, humanos, url=lambda t: f"http://x/{t}")
    assert "Pares comparados: 3 (na referência: fiel=1, infiel=2)" in texto
    assert "Vereditos com erro, sem nota: 1" in texto and "Discordâncias: 1" in texto
    assert "http://x/t2" in texto and "http://x/t0" not in texto
    assert "| infiel | 1 | 1 |" in texto


def test_referencia_fica_com_a_anotacao_mais_recente(monkeypatch):
    def score(valor, quando):
        return SimpleNamespace(subject=SimpleNamespace(kind="trace", id="t1"), value=valor, comment=None, timestamp=quando)
    api = SimpleNamespace(scores=SimpleNamespace(get_many=lambda **_: SimpleNamespace(
        data=[score(True, 2), score(False, 1)], meta=SimpleNamespace(cursor=None))))
    monkeypatch.setattr(comum, "get_client", lambda: SimpleNamespace(api=api))
    assert comum.ler_referencia("fidelidade_aos_dados", ["t1"])["t1"]["valor"] == 1


def test_referencia_do_claude_cobre_a_selecao_e_nao_usa_nome_humano():
    ref = json.loads(gravar_referencia.ARQUIVO.read_text())
    scores = gravar_referencia.montar_scores(ref, {i["trace_id"] for i in comum.carregar_selecao()})
    assert len(scores) == 90 and {s["name"] for s in scores} == {"referencia_claude_fidelidade", "referencia_claude_postura"}
    with pytest.raises(SystemExit):
        gravar_referencia.montar_scores(ref, {"outro"})


def test_nome_da_rodada_separa_modelos_e_volta_pelo_ponto():
    nome = comum.nome_da_rodada("postura_seguranca", "v1", "gpt-5.4-mini", "dev")
    assert nome.split(".") == ["postura_seguranca", "v1", "gpt-5-4-mini", "dev"]
    assert nome != comum.nome_da_rodada("postura_seguranca", "v1", "claude-sonnet-5-5", "dev")


TURNO = {"trace_id": "t1", "persona": "p", "barco": "B", "data_hoje": "2027-01-15", "mensagem": "oi", "resposta": "olá", "tool_calls": []}


@pytest.mark.parametrize("texto,valor", [('{"raciocinio": "ok", "veredito": "fiel"}', 1), ("sem json", None)])
def test_avaliar_item_so_grava_score_com_veredito_valido(monkeypatch, texto, valor):
    gravados = []
    monkeypatch.setattr(rodar_juiz, "get_client", lambda: SimpleNamespace(create_score=lambda **k: gravados.append(k)))
    llm = SimpleNamespace(model="falso", chat=lambda *a, **k: LLMResponse(texto))
    linha = rodar_juiz.avaliar_item(Juiz("fidelidade_aos_dados", llm=llm), TURNO, "r1")
    assert linha["valor"] == valor and bool(linha["erro"]) == (valor is None)
    assert [(g["name"], g["score_id"], g["comment"]) for g in gravados] == (
        [("juiz_fidelidade_aos_dados", "t1-juiz_fidelidade_aos_dados", "[v1 · falso] ok")] if valor else [])


def test_fila_e_configs_sao_criadas_uma_vez_so():
    configs, filas = [], []

    def pagina(itens):
        return lambda **_: SimpleNamespace(data=list(itens), meta=SimpleNamespace(total_pages=1))

    def criar_config(**k):
        configs.append(SimpleNamespace(id=k["name"], is_archived=False, **k))
        return configs[-1]

    def criar(**k):
        filas.append(SimpleNamespace(id="f1", **k))
        return filas[-1]
    api = SimpleNamespace(score_configs=SimpleNamespace(get=pagina(configs), create=criar_config),
                          annotation_queues=SimpleNamespace(list_queues=pagina(filas), create_queue=criar))
    api.score_configs.get = lambda **_: pagina(configs)()
    api.annotation_queues.list_queues = lambda **_: pagina(filas)()
    for _ in range(2):
        assert criar_fila.garantir_fila(api, criar_fila.garantir_configs(api)) == "f1"
    assert [c.name for c in configs] == ["humano_fidelidade", "humano_postura"] and len(filas) == 1
    assert [c.label for c in configs[1].categories] == ["adequada", "ausente", "excessiva"]


def test_custo_nunca_e_parcial(monkeypatch):
    def cliente(custos):
        r = SimpleNamespace(data=[SimpleNamespace(total_cost=c) for c in custos], meta=SimpleNamespace(cursor=None))
        return lambda: SimpleNamespace(api=SimpleNamespace(observations=SimpleNamespace(get_many=lambda **_: r)))
    monkeypatch.setattr(comum, "get_client", cliente([0.01, 0.03]))
    assert comum.custo_da_rodada("r", 2, espera_s=0) == pytest.approx(0.04)
    assert comum.custo_da_rodada("r", 3, espera_s=0) is None
    monkeypatch.setattr(comum, "get_client", cliente([0.01, None]))
    assert comum.custo_da_rodada("r", 2, espera_s=0) is None


def test_resumo_de_custo_e_latencia():
    linhas = [{"latencia_s": 1.0, "cobrado": True}, {"latencia_s": 3.0, "cobrado": True}, {"latencia_s": None, "cobrado": False}]
    texto = custo_e_latencia(linhas, 0.04)
    assert "US$ 0.02000 por item (2 itens)" in texto and "2.0 s" in texto
    assert "não disponível" in custo_e_latencia(linhas, None)
