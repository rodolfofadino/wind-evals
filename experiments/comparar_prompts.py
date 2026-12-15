"""Compara variantes de prompt do Wind nos casos de evals/datasets.

    python -m experiments.comparar_prompts                                  # v1 x v2, todos os casos, 2 repetições
    python -m experiments.comparar_prompts --casos restricoes -r 3
    python -m experiments.comparar_prompts --variante v1=prompts/wind-system.v1.md --variante prod=@production

Variante: nome=arquivo (prompt local) ou nome=@label / nome=@versão (Prompt Management).
Cada variante vira um run do experimento no Langfuse, com um trace por item, e
as respostas completas vão para runs/<experimento>-<variante>.jsonl.
LLM não é determinístico: cada caso roda `-r` vezes e o que conta é a taxa.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict

import yaml
from langfuse import Evaluation, get_client

from app.agent import Barco, Prompt, Wind
from app.config import ROOT, config
from evals.evaluators.restricoes import avaliar_restricoes
from evals.evaluators.uso_de_tools import avaliar_uso_de_tools

DATASETS = ROOT / "evals" / "datasets"
EVALUATORS = [avaliar_restricoes, avaliar_uso_de_tools]
PADRAO = ["v1=prompts/wind-system.v1.md", "v2=prompts/wind-system.v2.md"]


def carregar_itens(conjuntos: list[str], repeticoes: int) -> list[dict]:
    itens = []
    for conjunto in conjuntos:
        for c in yaml.safe_load((DATASETS / f"{conjunto}.yaml").read_text()):
            for r in range(repeticoes):
                meta = {**c["metadata"], "caso": c["id"], "conjunto": conjunto, "repeticao": r}
                itens.append({"input": c["input"], "expected_output": None, "metadata": meta})
    return itens


def criar_prompt(origem: str) -> Prompt:
    if origem.startswith("@"):  # @production, @latest ou @3 (versão)
        alvo = origem[1:]
        return Prompt(version=int(alvo)) if alvo.isdigit() else Prompt(label=alvo)
    return Prompt(arquivo=str(ROOT / origem))


def taxas(*, item_results, **_) -> list[Evaluation]:
    valores: dict[str, list[float]] = defaultdict(list)
    for r in item_results:
        for e in r.evaluations:
            valores[e.name].append(e.value)
    return [Evaluation(name=f"{nome}_taxa", value=sum(v) / len(v), comment=f"{sum(v):g}/{len(v)}")
            for nome, v in valores.items()]


def rodar_variante(experimento: str, nome: str, origem: str, itens: list[dict], concorrencia: int):
    wind = Wind(prompt=criar_prompt(origem))

    def tarefa(*, item, **_):
        entrada = item["input"]
        turno = wind.responder([], entrada["mensagem"], Barco(**entrada["barco"]),
                               cenario=item["metadata"]["cenario"], tags=["experimento", f"variante:{nome}"])
        return {"resposta": turno.resposta, "tool_calls": turno.tool_calls}

    return get_client().run_experiment(
        name=experimento,
        run_name=f"{nome} · {config.wind_model}",
        description=f"Prompt {wind.prompt.nome}",
        data=itens,
        task=tarefa,
        evaluators=EVALUATORS,
        run_evaluators=[taxas],
        max_concurrency=concorrencia,
        metadata={"variante": nome, "prompt": wind.prompt.nome, "modelo": config.wind_model},
    )


def resumir(experimento: str, nome: str, resultado) -> dict[str, list[float]]:
    saida = ROOT / "runs" / f"{experimento}-{nome}.jsonl"
    saida.parent.mkdir(exist_ok=True)
    por_score: dict[str, list[float]] = defaultdict(list)
    por_caso: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    falhas = []
    with saida.open("w") as f:
        for r in resultado.item_results:
            caso = r.item["metadata"]["caso"]
            f.write(json.dumps({"caso": caso, "trace_id": r.trace_id, "output": r.output,
                                "scores": {e.name: e.value for e in r.evaluations},
                                "comentarios": {e.name: e.comment for e in r.evaluations}}, ensure_ascii=False) + "\n")
            for e in r.evaluations:
                por_score[e.name].append(e.value)
                por_caso[caso][e.name].append(e.value)
                if not e.value:
                    falhas.append((caso, e.name, e.comment))

    print(f"\n=== {nome}")
    for score, v in por_score.items():
        print(f"  {score:<18} {sum(v):g}/{len(v)} ({sum(v) / len(v):.0%})")
    print("  por caso:")
    for caso, scores in por_caso.items():
        print(f"    {caso:<26} " + "  ".join(f"{s}={sum(v):g}/{len(v)}" for s, v in scores.items()))
    for caso, score, comentario in falhas:
        print(f"  ✗ {caso} [{score}]: {(comentario or '')[:160]}")
    print(f"  respostas: {saida.relative_to(ROOT)}")
    if resultado.experiment_url:
        print(f"  {resultado.experiment_url}")
    return por_score


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--variante", action="append", help="nome=arquivo ou nome=@label; pode repetir")
    p.add_argument("--casos", action="append", help="arquivo em evals/datasets sem .yaml; pode repetir")
    p.add_argument("--experimento", default="wind-prompts")
    p.add_argument("-r", "--repeticoes", type=int, default=2)
    p.add_argument("--concorrencia", type=int, default=4)
    args = p.parse_args()

    conjuntos = args.casos or sorted(x.stem for x in DATASETS.glob("*.yaml"))
    itens = carregar_itens(conjuntos, args.repeticoes)
    print(f"{len(itens)} itens de {', '.join(conjuntos)} · modelo {config.wind_model}")
    for spec in args.variante or PADRAO:
        nome, origem = spec.split("=", 1)
        resumir(args.experimento, nome, rodar_variante(args.experimento, nome, origem, itens, args.concorrencia))
    get_client().flush()


if __name__ == "__main__":
    main()
