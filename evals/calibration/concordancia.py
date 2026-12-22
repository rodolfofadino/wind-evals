"""Compara o juiz com a anotação de referência e escreve resultados.md.

    python -m evals.calibration.concordancia

Existe porque concordância geral engana: se 90% das respostas são boas, um juiz que
aprova tudo concorda 90% das vezes. O kappa desconta o acaso, e as taxas de
verdadeiros positivos e negativos mostram de que lado o juiz erra.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from typing import Any

from evals.calibration.comum import CONJUNTOS, PASTA, REFERENCIA_PADRAO, REFERENCIAS, RODADAS, custo_da_rodada, ler_referencia
from evals.judges import JUIZES
from evals.traces import url_do_trace

RESULTADOS = PASTA / "resultados.md"
Pares = list[tuple[Any, Any]]  # (referência, juiz)
ORIGEM = {
    "humano": "Referência: anotação humana, feita na fila do Langfuse.",
    "claude": "Referência: anotação do Claude, sem revisão humana. Os números medem a concordância entre dois modelos "
              "e não provam que o juiz acerta como uma pessoa. Juiz da Anthropic é da mesma família de quem anotou: "
              "parte da concordância pode vir de vieses em comum, então a comparação com juízes de outros provedores não é neutra.",
}


def concordancia(pares: Pares) -> float | None:
    return sum(h == j for h, j in pares) / len(pares) if pares else None


def kappa(pares: Pares) -> float | None:
    """Cohen's kappa. Sem valor quando os dois usam uma única categoria: não há acaso a descontar."""
    if not pares:
        return None
    n = len(pares)
    ref, juiz = Counter(h for h, _ in pares), Counter(j for _, j in pares)
    observada = sum(h == j for h, j in pares)
    esperada = sum(ref[c] * juiz[c] for c in ref)  # em unidades de n², para comparar inteiros
    if esperada == n * n:
        return None
    return (observada * n - esperada) / (n * n - esperada)


def taxas_binarias(pares: Pares) -> tuple[float | None, float | None]:
    """(verdadeiros positivos, verdadeiros negativos). Positivo é a resposta que a referência aprovou (1)."""
    def taxa(classe: int) -> float | None:
        da_ref = [j for h, j in pares if h == classe]
        return sum(j == classe for j in da_ref) / len(da_ref) if da_ref else None
    return taxa(1), taxa(0)


def matriz(pares: Pares, categorias: list[Any]) -> list[list[int]]:
    """Linhas são a referência, colunas são o juiz."""
    conta = Counter(pares)
    return [[conta[(h, j)] for j in categorias] for h in categorias]


def _pct(v: float | None) -> str:
    return "indefinido" if v is None else f"{v:.0%}"


def _linha(texto: str, limite: int = 400) -> str:
    texto = " ".join(texto.split())
    return texto if len(texto) <= limite else texto[:limite] + "…"


def secao(juiz: str, conjunto: str, linhas: list[dict], notas: dict[str, dict], url=url_do_trace) -> str:
    rotulos = {valor: nome for nome, valor in JUIZES[juiz]["vereditos"].items()}
    validas = [x for x in linhas if not x["erro"] and x["trace_id"] in notas]
    pares = [(notas[x["trace_id"]]["valor"], x["valor"]) for x in validas]
    k = kappa(pares)
    por_classe = Counter(h for h, _ in pares)
    out = [f"### {conjunto}", "",
           f"- Pares comparados: {len(pares)} (na referência: "
           + ", ".join(f"{nome}={por_classe[v]}" for v, nome in rotulos.items()) + ")",
           f"- Vereditos com erro, sem nota: {sum(bool(x['erro']) for x in linhas)}",
           f"- Concordância geral: {_pct(concordancia(pares))}",
           f"- Cohen's kappa: {'indefinido' if k is None else f'{k:.2f}'}"]
    if JUIZES[juiz]["tipo"] == "BOOLEAN":
        vp, vn = taxas_binarias(pares)
        out += [f"- Verdadeiros positivos (a referência aprovou e o juiz também): {_pct(vp)}",
                f"- Verdadeiros negativos (a referência reprovou e o juiz também): {_pct(vn)}"]
    out += ["", "| referência ↓ / juiz → | " + " | ".join(rotulos.values()) + " |", "| --- |" + " --- |" * len(rotulos)]
    out += [f"| {nome} | " + " | ".join(map(str, numeros)) + " |"
            for nome, numeros in zip(rotulos.values(), matriz(pares, list(rotulos)))]
    diferentes = [x for x in validas if x["valor"] != notas[x["trace_id"]]["valor"]]
    out += ["", f"Discordâncias: {len(diferentes)}", ""]
    for x in diferentes:
        h = notas[x["trace_id"]]
        nota = f" Referência: {_linha(h['comentario'])}" if h["comentario"] else ""
        out.append(f"- [{x['trace_id'][:8]}]({url(x['trace_id'])}) ({x['persona']}): referência `{rotulos.get(h['valor'], h['valor'])}`, "
                   f"juiz `{rotulos[x['valor']]}`.{nota} Juiz: {_linha(x['raciocinio'])}")
    return "\n".join(out).rstrip()


def custo_e_latencia(linhas: list[dict], custo_usd: float | None) -> str:
    cobradas = sum(x["cobrado"] for x in linhas)
    latencias = [x["latencia_s"] for x in linhas if x["latencia_s"] is not None]
    custo = "não disponível no Langfuse" if custo_usd is None or not cobradas else \
        f"US$ {custo_usd:.4f} na rodada, US$ {custo_usd / cobradas:.5f} por item ({cobradas} itens)"
    latencia = f"{sum(latencias) / len(latencias):.1f} s por item" if latencias else "sem dados"
    return f"- Custo do juiz: {custo}\n- Latência média: {latencia}"


def montar_relatorio(referencia: str) -> str:
    partes = ["# Calibração dos juízes",
              "Gerado por `python -m evals.calibration.concordancia`. Não edite à mão: a próxima rodada sobrescreve.", ORIGEM[referencia]]
    for juiz in JUIZES:
        rodadas = sorted({tuple(a.name.split(".")[1:3]) for a in RODADAS.glob(f"{juiz}.*.jsonl")}, key=lambda r: (len(r[0]), r))
        for versao, modelo in rodadas:
            partes.append(f"## {juiz} · {versao} · {modelo}")
            for conjunto in CONJUNTOS:
                arquivo = RODADAS / f"{juiz}.{versao}.{modelo}.{conjunto}.jsonl"
                if not arquivo.exists():
                    continue
                linhas = [json.loads(x) for x in arquivo.read_text().splitlines()]
                resumo = json.loads(arquivo.with_suffix(".json").read_text())
                if resumo["custo_usd"] is None:  # a ingestão pode ter atrasado na hora da rodada
                    resumo["custo_usd"] = custo_da_rodada(resumo["rodada"], sum(x["cobrado"] for x in linhas), espera_s=0)
                notas = ler_referencia(juiz, [x["trace_id"] for x in linhas], referencia)
                partes.append(secao(juiz, conjunto, linhas, notas))
                partes.append(custo_e_latencia(linhas, resumo["custo_usd"]))
                partes.append(f"Modelo do juiz: `{resumo['modelo_juiz']}` · prompt `{resumo['hash_prompt']}` · {resumo['quando']}")
    return "\n\n".join(partes) + "\n"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--referencia", choices=list(REFERENCIAS), default=REFERENCIA_PADRAO, help="quem anotou os traces")
    args = p.parse_args()
    if not any(RODADAS.glob("*.jsonl")):
        raise SystemExit("Nenhuma rodada ainda. Rode antes: python -m evals.calibration.rodar_juiz")
    RESULTADOS.write_text(montar_relatorio(args.referencia))
    print(f"Escrito em evals/calibration/{RESULTADOS.name}")


if __name__ == "__main__":
    main()
