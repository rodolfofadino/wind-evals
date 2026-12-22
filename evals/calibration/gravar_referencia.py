"""Grava no Langfuse a referência anotada pelo Claude, com nome próprio.

    python -m evals.calibration.gravar_referencia

Existe porque o autor não é especialista em vela e delegou a anotação. O nome do
score diz quem anotou: `humano_*` fica reservado para anotação de uma pessoa. Pode
rodar de novo: o id do score é fixo, então atualiza em vez de duplicar.
"""

from __future__ import annotations

import json

from langfuse import get_client

from evals.calibration.comum import PASTA, REFERENCIAS, carregar_selecao
from evals.judges import JUIZES

ARQUIVO = PASTA / "referencia_claude.json"


def montar_scores(referencia: dict, selecionados: set[str]) -> list[dict]:
    if {i["trace_id"] for i in referencia["itens"]} != selecionados:
        raise SystemExit("A referência não cobre exatamente os traces de selecao.json.")
    scores = []
    for item in referencia["itens"]:
        for juiz, nome in REFERENCIAS["claude"].items():
            nota = item[juiz]
            if nota["valor"] not in JUIZES[juiz]["vereditos"].values():
                raise SystemExit(f"Valor inválido para {juiz} em {item['trace_id']}: {nota['valor']}")
            scores.append({"score_id": f"{item['trace_id']}-{nome}", "trace_id": item["trace_id"], "name": nome,
                           "value": nota["valor"], "data_type": JUIZES[juiz]["tipo"], "comment": nota["comentario"],
                           "metadata": {"anotador": referencia["anotador"], "duvida": nota["duvida"]}})
    return scores


def main() -> None:
    scores = montar_scores(json.loads(ARQUIVO.read_text()), {i["trace_id"] for i in carregar_selecao()})
    for s in scores:
        get_client().create_score(**s)
    get_client().flush()
    print(f"{len(scores)} scores gravados: {', '.join(REFERENCIAS['claude'].values())}")


if __name__ == "__main__":
    main()
