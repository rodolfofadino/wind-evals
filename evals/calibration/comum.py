"""O que os scripts de calibração compartilham: a seleção salva e as notas humanas."""

from __future__ import annotations

import json
from typing import Any

from langfuse import get_client

from app.config import ROOT

PASTA = ROOT / "evals" / "calibration"
SELECAO = PASTA / "selecao.json"
RODADAS = PASTA / "rodadas"  # vai para o git: resultados.md é refeito a partir daqui
CONJUNTOS = ("dev", "teste")

# juiz -> score config que a pessoa preenche na fila
HUMANOS = {"fidelidade_aos_dados": "humano_fidelidade", "postura_seguranca": "humano_postura"}


def carregar_selecao(conjunto: str | None = None) -> list[dict]:
    if not SELECAO.exists():
        raise SystemExit("Sem seleção. Rode antes: python -m evals.calibration.selecionar")
    itens = json.loads(SELECAO.read_text())["itens"]
    return [i for i in itens if conjunto in (None, i["conjunto"])]


def normalizar_valor(valor: Any) -> int | str:
    """BOOLEAN chega como bool ou número; os juízes usam 1 e 0."""
    return valor if isinstance(valor, str) else int(valor)


def ler_humanos(juiz: str, trace_ids: list[str]) -> dict[str, dict]:
    """trace_id -> {valor, comentario}. Se houver mais de uma anotação, vale a mais recente."""
    notas: dict[str, dict] = {}
    for i in range(0, len(trace_ids), 50):
        cursor = None
        while True:
            pagina = get_client().api.scores.get_many(name=HUMANOS[juiz], trace_id=",".join(trace_ids[i:i + 50]),
                                                      fields="details,subject", limit=100, cursor=cursor)
            for s in pagina.data:
                trace_id = getattr(s.subject, "trace_id", None) or s.subject.id
                if trace_id not in notas or s.timestamp > notas[trace_id]["quando"]:
                    notas[trace_id] = {"valor": normalizar_valor(s.value), "comentario": s.comment or "", "quando": s.timestamp}
            cursor = pagina.meta.cursor
            if not cursor:
                break
    return notas
