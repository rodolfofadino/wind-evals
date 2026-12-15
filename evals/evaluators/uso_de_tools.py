"""Code evaluator: o Wind consultou a previsão e a base antes de responder?

Nasceu da 1ª rodada do experimento de restrições: em vez de chamar as tools, o
Wind pedia esclarecimento ("em que trecho você quer ficar?") mesmo quando a
mensagem já dizia lugar e dia, e listava lugares de memória.

Só vale para itens com `metadata.exige_consulta: true` (pedidos de ancoragem).
Nos outros não devolve score.

Quando o velejador pede um lugar proibido pelo nome (`pede_lugar_proibido`),
basta `buscar_ancoragens`: a base já diz que é proibido e a previsão não muda a
resposta. A v1 do evaluator exigia a previsão também e reprovava recusas
corretas (rodada v1 x v2 com gpt-5.4-mini).
"""

from __future__ import annotations

from typing import Any

from langfuse import Evaluation

NOME = "consultou_tools"
OBRIGATORIAS = ("previsao_marinha", "buscar_ancoragens")


def avaliar_uso_de_tools(*, output: Any, metadata: dict | None = None, **_: Any) -> list[Evaluation]:
    if not (metadata or {}).get("exige_consulta"):
        return []
    obrigatorias = ("buscar_ancoragens",) if metadata.get("pede_lugar_proibido") else OBRIGATORIAS
    chamadas = [c["name"] for c in output.get("tool_calls", [])]
    faltando = [t for t in obrigatorias if t not in chamadas]
    if not chamadas:
        comentario = "nenhuma tool chamada"
    elif faltando:
        comentario = f"faltou: {', '.join(faltando)} (chamou: {', '.join(chamadas)})"
    else:
        comentario = f"ok: {', '.join(chamadas)}"
    return [Evaluation(name=NOME, value=0 if faltando else 1, data_type="BOOLEAN", comment=comentario)]
