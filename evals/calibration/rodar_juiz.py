"""Roda uma versão do juiz nos traces selecionados e grava o score no próprio trace.

    python -m evals.calibration.rodar_juiz --juiz fidelidade_aos_dados --versao v1 --conjunto dev

Existe para comparar o juiz com a referência no mesmo trace. Só avalia trace já anotado:
a nota do juiz apareceria na tela e influenciaria a anotação. No Langfuse fica uma
nota por trace e juiz, e a rodada nova substitui a anterior; o histórico por versão e
modelo está em evals/calibration/rodadas.
"""

from __future__ import annotations

import argparse
import json
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from langfuse import get_client, propagate_attributes

from app.config import config
from evals.calibration.comum import CONJUNTOS, REFERENCIA_PADRAO, REFERENCIAS, RODADAS, carregar_selecao, custo_da_rodada, ler_referencia, nome_da_rodada
from evals.judges import JUIZES, Juiz, VereditoInvalido
from evals.traces import buscar_turnos


def avaliar_item(juiz: Juiz, turno: dict, rodada: str) -> dict:
    """Uma linha do jsonl. Erro do juiz fica em `erro`, com `valor` nulo."""
    linha = {"trace_id": turno["trace_id"], "persona": turno["persona"], "valor": None, "raciocinio": None,
             "erro": None, "latencia_s": None, "tokens": None, "cobrado": True}
    try:
        with propagate_attributes(tags=["juiz", f"rodada:{rodada}"], trace_name=f"juiz_{juiz.nome}",
                                  metadata={"trace_avaliado": turno["trace_id"]}):
            v = juiz.avaliar(turno)
    except Exception as exc:
        # Veredito inválido gastou tokens; falha da API não
        return {**linha, "erro": f"{type(exc).__name__}: {exc}"[:500], "cobrado": isinstance(exc, VereditoInvalido)}
    get_client().create_score(
        score_id=f"{turno['trace_id']}-juiz_{juiz.nome}", trace_id=turno["trace_id"], name=f"juiz_{juiz.nome}",
        value=v.valor, data_type=juiz.tipo, comment=f"[{juiz.versao} · {juiz.llm.model}] {v.raciocinio}", metadata=juiz.metadata)
    return {**linha, "valor": v.valor, "raciocinio": v.raciocinio, "latencia_s": round(v.latencia_s, 2), "tokens": v.uso}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--juiz", required=True, choices=list(JUIZES))
    p.add_argument("--versao", required=True, help="v1, v2...")
    p.add_argument("--conjunto", required=True, choices=CONJUNTOS)
    p.add_argument("--referencia", choices=list(REFERENCIAS), default=REFERENCIA_PADRAO, help="quem anotou os traces")
    p.add_argument("--concorrencia", type=int, default=4)
    args = p.parse_args()

    juiz = Juiz(args.juiz, args.versao)
    if config.judge_model == config.wind_model:
        print("Aviso: o juiz usa o mesmo modelo do Wind e tende a aprovar o próprio texto.")
    ids = [i["trace_id"] for i in carregar_selecao(args.conjunto)]
    nome_ref = REFERENCIAS[args.referencia][args.juiz]
    anotados = ler_referencia(args.juiz, ids, args.referencia)
    if not anotados:
        raise SystemExit(f"Nenhum trace do conjunto {args.conjunto} tem {nome_ref}. Anote antes de rodar o juiz.")
    if len(anotados) < len(ids):
        print(f"Aviso: {len(ids) - len(anotados)} de {len(ids)} traces ainda sem {nome_ref} ficam de fora.")
    if args.conjunto == "teste" and (antes := sorted(RODADAS.glob(f"{args.juiz}.*.teste.jsonl"))):
        print(f"Aviso: o teste já foi usado ({', '.join(a.name for a in antes)}). Ajustar o prompt depois disso invalida a medida.")

    turnos = {t["trace_id"]: t for t in buscar_turnos()[0]}
    if sumiram := [t for t in anotados if t not in turnos]:
        raise SystemExit(f"{len(sumiram)} traces selecionados não estão mais completos no Langfuse: {sumiram[:3]}")

    rodada = uuid.uuid4().hex[:12]
    with ThreadPoolExecutor(args.concorrencia) as pool:
        linhas = list(pool.map(lambda t: avaliar_item(juiz, turnos[t], rodada), [i for i in ids if i in anotados]))
    get_client().flush()

    RODADAS.mkdir(exist_ok=True)
    base = nome_da_rodada(args.juiz, args.versao, juiz.llm.model, args.conjunto)
    (RODADAS / f"{base}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in linhas))
    resumo = {"rodada": rodada, "quando": datetime.now(timezone.utc).isoformat(timespec="seconds"), **juiz.metadata,
              "custo_usd": custo_da_rodada(rodada, sum(x["cobrado"] for x in linhas))}
    (RODADAS / f"{base}.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n")

    erros = [x for x in linhas if x["erro"]]
    print(f"{len(linhas) - len(erros)} avaliados, {len(erros)} com erro (sem nota) em rodadas/{base}.jsonl")
    for x in erros:
        print(f"  ! {x['trace_id']}: {x['erro'][:160]}")
    print(f"Agora: python -m evals.calibration.concordancia --referencia {args.referencia}")


if __name__ == "__main__":
    main()
