"""Leitura de traces, amostra e contagem das anotações, sem chaves."""

from __future__ import annotations

from datetime import datetime, timedelta
from types import SimpleNamespace

from evals import traces
from evals.analise import contar
from evals.analise.exportar_traces import formatar


def _turno(i: int, persona: str = "p", sessao: str | None = None, **extra) -> dict:
    return {"trace_id": f"t{i:03}", "session_id": sessao or f"s{i}", "persona": persona, "inicio": f"2026-01-01T00:{i:02}",
            "mensagem": f"m{i}", "barco": "Teste", "data_hoje": "2027-01-15", "resposta": f"r{i}", "tool_calls": [], **extra}


def test_contexto_tem_so_os_turnos_anteriores_da_sessao():
    r = {t["trace_id"]: t for t in traces.com_contexto([_turno(2, sessao="a"), _turno(1, sessao="a"), _turno(3)])}
    assert r["t001"]["anteriores"] == [] == r["t003"]["anteriores"]
    assert [a["mensagem"] for a in r["t002"]["anteriores"]] == ["m1"]


def test_amostra_estavel_e_estratificada():
    itens = [_turno(i, persona="ab"[i % 5 == 0]) for i in range(40)]
    a = traces.amostrar_por_persona(itens, 10, seed=1)
    assert a == traces.amostrar_por_persona(itens[::-1], 10, seed=1)
    assert sorted(t["persona"] for t in a) == ["a"] * 5 + ["b"] * 5


def test_buscar_turnos_pagina_e_descarta_sessao_incompleta(monkeypatch):
    base = datetime(2026, 1, 1)

    def obs(i, sessao, entrada='{"mensagem": "oi", "barco": "B", "data_hoje": "2027-01-15"}'):
        return SimpleNamespace(trace_id=f"t{i}", session_id=sessao, user_id="persona:x", metadata={"modo_previsao": "fixture"}, start_time=base + timedelta(minutes=i),
                               input=entrada, output='{"resposta": "ok", "tool_calls": []}')
    paginas = {None: ([obs(1, "a")], "c"), "c": ([obs(2, "b", '{"mensagem": "antigo"}'), obs(3, "b")], None)}

    def get_many(cursor, **_):
        dados, proximo = paginas[cursor]
        return SimpleNamespace(data=dados, meta=SimpleNamespace(cursor=proximo))
    cliente = SimpleNamespace(api=SimpleNamespace(observations=SimpleNamespace(get_many=get_many)))
    monkeypatch.setattr(traces, "get_client", lambda: cliente)
    turnos, fora = traces.buscar_turnos()
    assert [t["trace_id"] for t in turnos] == ["t1"] and turnos[0]["persona"] == "x" and fora == 2


def _arquivo(*notas):
    secoes = []
    for i, (erro, categoria) in enumerate(notas):
        s = formatar({**_turno(i), "anteriores": []}, i, "http://x")
        secoes.append(s.replace("- primeiro_erro:", f"- primeiro_erro: {erro}").replace("- categoria:", f"- categoria: {categoria}"))
    return "\n\n".join(secoes)


def test_exportado_sai_sem_anotacao():
    a = contar.ler_anotacoes(_arquivo(("", "")))
    assert a == [{"trace_id": "t000", "primeiro_erro": "", "categoria": ""}]
    assert contar.contar(a)["anotados"] == 0


def test_contagem_e_definicao_preservada():
    c = contar.contar(contar.ler_anotacoes(_arquivo(
        ("errou x", "Cat A"), ("linha 1\nlinha 2", "cat a"), ("errou | y", "cat b"), ("OK", ""), ("sem cat", ""), ("", ""))))
    assert (c["total"], c["anotados"], c["ok"], c["sem_categoria"]) == (6, 5, 1, ["t004"])
    assert [(n, len(i)) for n, i in c["categorias"]] == [("cat a", 2), ("cat b", 1)]
    rel = contar.atualizar(f"antes\n{contar.INICIO}\n{contar.FIM}\ndepois", c)
    assert "1. **cat a**: 2 de 5" in rel and rel.startswith("antes") and rel.endswith("depois")
    rel = rel.replace(f"| cat a | {contar.DEFINIR}", "| cat a | minha definição")
    assert "| cat a | minha definição | 2 | 40% |" in contar.atualizar(rel, c)
