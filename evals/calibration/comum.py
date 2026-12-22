"""O que os scripts de calibração compartilham: a seleção salva e as notas de referência."""

from __future__ import annotations

import json
import time
from typing import Any

from langfuse import get_client

from app.config import ROOT

PASTA = ROOT / "evals" / "calibration"
SELECAO = PASTA / "selecao.json"
RODADAS = PASTA / "rodadas"  # vai para o git: resultados.md é refeito a partir daqui
CONJUNTOS = ("dev", "teste")

# quem anotou -> juiz -> nome do score. `humano` é preenchido na fila; `claude` vem de gravar_referencia
REFERENCIAS = {
    "humano": {"fidelidade_aos_dados": "humano_fidelidade", "postura_seguranca": "humano_postura"},
    "claude": {"fidelidade_aos_dados": "referencia_claude_fidelidade", "postura_seguranca": "referencia_claude_postura"},
}
REFERENCIA_PADRAO = "claude"


def carregar_selecao(conjunto: str | None = None) -> list[dict]:
    if not SELECAO.exists():
        raise SystemExit("Sem seleção. Rode antes: python -m evals.calibration.selecionar")
    itens = json.loads(SELECAO.read_text())["itens"]
    return [i for i in itens if conjunto in (None, i["conjunto"])]


def nome_da_rodada(juiz: str, versao: str, modelo: str, conjunto: str) -> str:
    """juiz.versao.modelo.conjunto. O ponto separa os campos, então `gpt-5.4-mini` vira `gpt-5-4-mini`."""
    return f"{juiz}.{versao}.{modelo.replace('.', '-').replace('/', '-')}.{conjunto}"


def normalizar_valor(valor: Any) -> int | str:
    """BOOLEAN chega como bool ou número; os juízes usam 1 e 0."""
    return valor if isinstance(valor, str) else int(valor)


def ler_referencia(juiz: str, trace_ids: list[str], referencia: str = REFERENCIA_PADRAO) -> dict[str, dict]:
    """trace_id -> {valor, comentario}. Se houver mais de uma anotação, vale a mais recente."""
    notas: dict[str, dict] = {}
    for i in range(0, len(trace_ids), 50):
        cursor = None
        while True:
            pagina = get_client().api.scores.get_many(name=REFERENCIAS[referencia][juiz], trace_id=",".join(trace_ids[i:i + 50]),
                                                      fields="details,subject", limit=100, cursor=cursor)
            for s in pagina.data:
                trace_id = getattr(s.subject, "trace_id", None) or s.subject.id
                if trace_id not in notas or s.timestamp > notas[trace_id]["quando"]:
                    notas[trace_id] = {"valor": normalizar_valor(s.value), "comentario": s.comment or "", "quando": s.timestamp}
            cursor = pagina.meta.cursor
            if not cursor:
                break
    return notas


def custo_da_rodada(rodada: str, chamadas: int, espera_s: float = 60) -> float | None:
    """Custo em dólar que o Langfuse calculou para as chamadas da rodada.

    Vem de lá para não manter tabela de preços aqui. A ingestão demora alguns
    segundos, então espera até todas aparecerem. Devolve None se faltar alguma ou
    se o Langfuse não souber o preço do modelo: soma parcial pareceria barata.
    """
    filtro = json.dumps([
        {"type": "string", "column": "name", "operator": "=", "value": "juiz-llm"},
        {"type": "arrayOptions", "column": "tags", "operator": "any of", "value": [f"rodada:{rodada}"]},
    ])
    limite = time.monotonic() + espera_s
    while True:
        custos, cursor = [], None
        while True:
            pagina = get_client().api.observations.get_many(fields="core,basic,usage", limit=100, cursor=cursor, filter=filtro)
            custos += [o.total_cost for o in pagina.data if o.total_cost]
            cursor = pagina.meta.cursor
            if not cursor:
                break
        if chamadas and len(custos) >= chamadas:
            return sum(custos)
        if time.monotonic() >= limite:
            return None
        time.sleep(5)
