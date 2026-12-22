"""Code evaluator: a busca de ancoragens usou uma direção de vento que a previsão trouxe?

Nasceu do experimento v1 x v2: a v2 pedia as duas consultas "já na primeira resposta",
e o Wind passou a chamar as duas juntas, chutando a direção antes de ver a previsão.
`consultou_tools` aprovava, porque as tools foram chamadas, e o juiz de fidelidade só
pegava quando o chute aparecia no texto.

Basta uma busca com a direção certa: refazer a busca depois de ver a previsão é correto.
Aceita qualquer direção prevista, sem conferir se é a do período pedido. Sem previsão ou
sem busca por direção não há o que comparar e não devolve score.
"""

from __future__ import annotations

from typing import Any

from langfuse import Evaluation

from app.tools import direcao_para_setor

NOME = "direcao_da_busca"


def avaliar_direcao_da_busca(*, output: Any, **_: Any) -> list[Evaluation]:
    previstos, buscados = [], []
    for c in output.get("tool_calls", []):
        if c["name"] == "previsao_marinha" and isinstance(c.get("result"), dict):
            previstos += [p["setor_vento"] for p in c["result"].get("previsao", [])]
        elif c["name"] == "buscar_ancoragens" and c.get("arguments", {}).get("direcao_vento_graus") is not None:
            buscados.append(direcao_para_setor(c["arguments"]["direcao_vento_graus"]))
    if not previstos or not buscados:
        return []
    certo = any(b in previstos for b in buscados)
    comentario = f"previsto: {', '.join(dict.fromkeys(previstos))}; buscou: {', '.join(buscados)}"
    return [Evaluation(name=NOME, value=int(certo), data_type="BOOLEAN", comment=comentario)]
