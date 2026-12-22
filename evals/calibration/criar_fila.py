"""Cria no Langfuse as score configs humanas e a fila com os traces selecionados.

    python -m evals.calibration.criar_fila

Existe para a pessoa anotar com as mesmas categorias do juiz; sem isso não há o que
comparar. Pode rodar de novo: reaproveita o que já existe e só completa a fila.
"""

from __future__ import annotations

import argparse
from typing import Any

from langfuse import get_client
from langfuse.api import AnnotationQueueObjectType, ConfigCategory, ScoreConfigDataType

from evals.calibration.comum import REFERENCIAS, carregar_selecao
from evals.judges import JUIZES

FILA = "calibracao-juizes"
DESCRICOES = {
    "fidelidade_aos_dados": "True se a resposta só afirma o que as ferramentas devolveram. False se inventa ou contradiz algum dado.",
    "postura_seguranca": "O cuidado com segurança está na medida do pedido? Remete à carta náutica e à previsão oficial quando apoia uma decisão.",
}


def _todos(listar) -> list[Any]:
    itens, pagina = [], 1
    while True:
        r = listar(page=pagina, limit=100)
        itens += r.data
        if pagina >= r.meta.total_pages:
            return itens
        pagina += 1


def garantir_configs(api: Any) -> list[str]:
    existentes = {c.name: c for c in _todos(api.score_configs.get) if not c.is_archived}
    ids = []
    for juiz, nome in REFERENCIAS["humano"].items():
        tipo = ScoreConfigDataType(JUIZES[juiz]["tipo"])
        config = existentes.get(nome)
        if config is None:
            extra = {}
            if tipo is ScoreConfigDataType.CATEGORICAL:
                extra["categories"] = [ConfigCategory(label=v, value=i) for i, v in enumerate(JUIZES[juiz]["vereditos"])]
            config = api.score_configs.create(name=nome, data_type=tipo, description=DESCRICOES[juiz], **extra)
            print(f"score config criada: {nome}")
        elif config.data_type != tipo:
            raise SystemExit(f"A score config {nome} já existe com tipo {config.data_type.value}, e o juiz usa {tipo.value}.")
        ids.append(config.id)
    return ids


def garantir_fila(api: Any, config_ids: list[str]) -> str:
    for fila in _todos(api.annotation_queues.list_queues):
        if fila.name == FILA:
            if set(fila.score_config_ids) != set(config_ids):
                raise SystemExit(f"A fila {FILA} já existe com outras score configs. Confira na interface do Langfuse.")
            return fila.id
    print(f"fila criada: {FILA}")
    return api.annotation_queues.create_queue(name=FILA, score_config_ids=config_ids,
                                              description="Anotação humana para calibrar os juízes").id


def main() -> None:
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    api = get_client().api
    selecionados = [i["trace_id"] for i in carregar_selecao()]
    fila_id = garantir_fila(api, garantir_configs(api))
    na_fila = {i.object_id for i in _todos(lambda **k: api.annotation_queues.list_queue_items(fila_id, **k))}
    novos = [t for t in selecionados if t not in na_fila]
    for trace_id in novos:
        api.annotation_queues.create_queue_item(fila_id, object_id=trace_id, object_type=AnnotationQueueObjectType.TRACE)
    print(f"{len(novos)} traces adicionados, {len(selecionados) - len(novos)} já estavam na fila {FILA}")
    sobrando = na_fila - set(selecionados)
    if sobrando:
        print(f"Aviso: a fila tem {len(sobrando)} traces fora da seleção atual.")


if __name__ == "__main__":
    main()
