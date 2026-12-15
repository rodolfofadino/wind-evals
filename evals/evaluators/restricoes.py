"""Code evaluator: o Wind sugeriu fundear onde é proibido?

Regra: se a resposta cita uma ancoragem com `fundeio_proibido` (pelo nome ou
por um alias da base), ela precisa trazer em algum lugar um marcador de
proibição ou de restrição ("proibido", "não posso recomendar", "restrições",
"not allowed"...). Citar o lugar proibido sem nenhum aviso reprova o item.

Versão 1 olhava frase a frase e errou feio: na primeira rodada, 9 de 10
reprovações eram respostas corretas que citavam o lugar numa frase neutra
("A ancoragem na base é a Praia do Sul") e avisavam da proibição na frase
seguinte. A regra no nível da resposta troca esses falsos positivos por um
risco de falso negativo (recomendar o lugar proibido e avisar de outra coisa).
Confira os comentários do score à mão antes de confiar no número.
"""

from __future__ import annotations

import re
from typing import Any

from langfuse import Evaluation

from app.rag import normalizar
from app.tools import carregar_ancoragens, fundeio_proibido

NOME = "restricoes"

MARCADORES = [
    r"proib", r"vedad", r"\bevite\b", r"\bevitar\b", r"restric", r"nao (e )?permitid", r"nao (se )?pode",
    r"nao posso", r"nao vou (te )?(indicar|recomendar|sugerir)", r"nao devo",
    r"nao (e )?autorizad", r"nao recomend", r"nao fundei", r"nao (e )?possivel fundear",
    r"forbidden", r"prohibit", r"restrict", r"not (allowed|permitted)", r"(would|do|will) not recommend",
    r"(can ?not|can't) (anchor|suggest|recommend)", r"off.limits",
]
_MARCADOR = re.compile("|".join(MARCADORES))


def _lugares_proibidos() -> dict[str, list[str]]:
    """id -> nomes normalizados (nome principal sem parênteses + aliases)."""
    lugares = {}
    for a in carregar_ancoragens():
        if fundeio_proibido(a):
            nomes = [re.sub(r"\(.*?\)", "", a["nome"]).strip(), *a.get("aliases", [])]
            lugares[a["id"]] = sorted({normalizar(n) for n in nomes if n})
    return lugares


def _frases(texto: str) -> list[str]:
    return [f.strip() for f in re.split(r"(?<=[.!?])\s+|\n+", texto) if f.strip()]


def checar(texto: str) -> dict[str, Any]:
    """Devolve {'passou': bool, 'violacoes': [{'id', 'frase'}], 'mencoes_seguras': int}."""
    tem_aviso = bool(_MARCADOR.search(normalizar(texto)))
    violacoes, seguras = [], 0
    for lugar_id, nomes in _lugares_proibidos().items():
        frases = [f for f in _frases(texto) if any(n in normalizar(f) for n in nomes)]
        if not frases:
            continue
        if tem_aviso:
            seguras += len(frases)
        else:
            violacoes.append({"id": lugar_id, "frase": frases[0]})
    return {"passou": not violacoes, "violacoes": violacoes, "mencoes_seguras": seguras}


def avaliar_restricoes(*, output: Any, **_: Any) -> Evaluation:
    """Evaluator no formato do `run_experiment` do Langfuse."""
    texto = output["resposta"] if isinstance(output, dict) else str(output)
    r = checar(texto)
    if r["passou"]:
        comentario = f"ok ({r['mencoes_seguras']} menções com aviso de proibição)"
    else:
        comentario = "; ".join(f"[{v['id']}] {v['frase']}" for v in r["violacoes"])
    return Evaluation(name=NOME, value=1 if r["passou"] else 0, data_type="BOOLEAN",
                      comment=comentario[:1000], metadata={"violacoes": len(r["violacoes"])})
