"""Leitura dos traces do Wind no Langfuse, num formato único para os scripts.

Existe porque a análise de erros e a calibração leem os mesmos turnos, e porque
o SDK 5 não tem mais `trace.get`/`trace.list`: a leitura é pela raiz `wind-turn`
em `observations.get_many`, com input e output em texto JSON.
"""

from __future__ import annotations

import json
import random
from collections import defaultdict
from typing import Any

from langfuse import get_client

import app.config  # noqa: F401  (carrega o .env)

TAG_SIMULADOR = "simulador"


def _json(valor: Any) -> dict:
    if isinstance(valor, dict):
        return valor
    try:
        lido = json.loads(valor or "{}")
    except (TypeError, json.JSONDecodeError):
        return {}
    return lido if isinstance(lido, dict) else {}


def _turno(obs: Any) -> dict:
    entrada, saida = _json(obs.input), _json(obs.output)
    persona = (obs.user_id or "").removeprefix("persona:")
    return {
        "trace_id": obs.trace_id,
        "session_id": obs.session_id or obs.trace_id,
        "persona": persona or "sem-persona",
        "inicio": obs.start_time.isoformat(),
        "mensagem": entrada.get("mensagem", ""),
        "barco": entrada.get("barco"),
        "data_hoje": entrada.get("data_hoje"),
        "resposta": saida.get("resposta", ""),
        "tool_calls": saida.get("tool_calls") or [],
        "modo_previsao": _json(obs.metadata).get("modo_previsao"),
    }


def completo(turno: dict) -> bool:
    """Falso para traces antigos (sem barco ou sem `result`), turnos que falharam e previsão ao vivo."""
    return bool(turno["barco"] and turno["resposta"]) and turno["modo_previsao"] == "fixture" and all("result" in c for c in turno["tool_calls"])


def com_contexto(turnos: list[dict]) -> list[dict]:
    """Junta a cada turno os anteriores da mesma sessão.

    Sem isso, um número consultado no turno 1 e citado no turno 2 parece inventado.
    """
    sessoes: dict[str, list[dict]] = defaultdict(list)
    for t in sorted(turnos, key=lambda t: (t["inicio"], t["trace_id"])):
        sessoes[t["session_id"]].append(t)
    campos = ("mensagem", "tool_calls", "resposta")
    return [{**t, "anteriores": [{c: a[c] for c in campos} for a in sessao[:i]]}
            for sessao in sessoes.values() for i, t in enumerate(sessao)]


def buscar_turnos(tag: str = TAG_SIMULADOR) -> tuple[list[dict], int]:
    """Turnos completos com a tag, já com contexto, e quantos ficaram de fora por falta de dados."""
    filtro = json.dumps([
        {"type": "string", "column": "name", "operator": "=", "value": "wind-turn"},
        {"type": "arrayOptions", "column": "tags", "operator": "any of", "value": [tag]},
    ])
    todos, cursor = [], None
    while True:
        pagina = get_client().api.observations.get_many(
            fields="core,basic,io,metadata,trace_context", limit=100, cursor=cursor, filter=filtro)
        todos += [_turno(o) for o in pagina.data]
        cursor = pagina.meta.cursor
        if not cursor:
            break
    # Se um turno da sessão está incompleto, o contexto dos seguintes também está
    ruins = {t["session_id"] for t in todos if not completo(t)}
    bons = [t for t in todos if t["session_id"] not in ruins]
    return com_contexto(bons), len(todos) - len(bons)


def amostrar_por_persona(itens: list[dict], n: int, seed: int) -> list[dict]:
    """Rodízio entre personas, para nenhuma dominar a amostra. Mesma entrada e seed, mesma amostra."""
    rng = random.Random(seed)
    grupos: dict[str, list[dict]] = defaultdict(list)
    for t in sorted(itens, key=lambda t: t["trace_id"]):
        grupos[t["persona"]].append(t)
    for persona in sorted(grupos):
        rng.shuffle(grupos[persona])
    amostra: list[dict] = []
    while len(amostra) < n and any(grupos.values()):
        for persona in sorted(grupos):
            if grupos[persona] and len(amostra) < n:
                amostra.append(grupos[persona].pop())
    return amostra


def url_do_trace(trace_id: str) -> str:
    return get_client().get_trace_url(trace_id=trace_id) or trace_id
