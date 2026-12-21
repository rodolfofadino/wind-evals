"""Escolhe os traces da calibração e divide em dev e teste.

    python -m evals.calibration.selecionar -n 45

Existe para a divisão ser decidida uma vez, antes de olhar qualquer nota: o prompt
do juiz é ajustado no dev, e o teste só mede no fim. Usa no máximo um turno por
conversa, para a mesma conversa nunca aparecer nos dois conjuntos.
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict

from evals.calibration.comum import SELECAO
from evals.traces import amostrar_por_persona, buscar_turnos


def um_por_conversa(turnos: list[dict], seed: int) -> list[dict]:
    sessoes: dict[str, list[dict]] = defaultdict(list)
    for t in sorted(turnos, key=lambda t: t["trace_id"]):
        sessoes[t["session_id"]].append(t)
    rng = random.Random(seed)
    return [rng.choice(sessoes[s]) for s in sorted(sessoes)]


def dividir(amostra: list[dict], seed: int, fracao_dev: float = 0.6) -> list[dict]:
    """Divide dentro de cada persona, para dev e teste terem a mesma mistura."""
    grupos: dict[str, list[dict]] = defaultdict(list)
    for t in sorted(amostra, key=lambda t: t["trace_id"]):
        grupos[t["persona"]].append(t)
    rng = random.Random(seed)
    itens = []
    for persona in sorted(grupos):
        rng.shuffle(grupos[persona])
        corte = round(len(grupos[persona]) * fracao_dev)
        itens += [{"trace_id": t["trace_id"], "session_id": t["session_id"], "persona": persona,
                   "conjunto": "dev" if i < corte else "teste"} for i, t in enumerate(grupos[persona])]
    return itens


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-n", type=int, default=45, help="entre 40 e 50")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--sobrescrever", action="store_true", help="refaz a divisão; invalida as rodadas já feitas")
    args = p.parse_args()

    if SELECAO.exists() and not args.sobrescrever:
        raise SystemExit(f"{SELECAO.name} já existe. Trocar a divisão no meio contamina o teste; use --sobrescrever se for isso mesmo.")
    turnos, fora = buscar_turnos()
    if fora:
        print(f"{fora} traces ignorados por estarem incompletos ou com previsão ao vivo.")
    amostra = amostrar_por_persona(um_por_conversa(turnos, args.seed), args.n, args.seed)
    if len(amostra) < args.n:
        raise SystemExit(f"Só há {len(amostra)} conversas completas para {args.n} vagas. Gere mais: python -m simulator.run -n 100")
    itens = dividir(amostra, args.seed)
    SELECAO.write_text(json.dumps({"seed": args.seed, "itens": itens}, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(itens)} traces em {SELECAO.name}: {dict(Counter(i['conjunto'] for i in itens))}")
    for persona, n in sorted(Counter(i["persona"] for i in itens).items()):
        print(f"  {persona:<28} {n}")


if __name__ == "__main__":
    main()
