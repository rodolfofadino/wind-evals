"""Conta as categorias anotadas à mão e escreve a tabela e o top 5.

    python -m evals.analise.contar

Existe para o top 5 sair da contagem, e não da memória de quem leu. Só atualiza o
trecho entre os marcadores de evals/analise-de-erros.md e preserva as definições
já escritas. Trace sem anotação não entra na conta.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

from app.config import ROOT
from evals.analise.exportar_traces import ANOTACOES

RELATORIO = ROOT / "evals" / "analise-de-erros.md"
INICIO, FIM = "<!-- contagem:inicio -->", "<!-- contagem:fim -->"
DEFINIR = "_(definir)_"

_TRACE = re.compile(r"^<!-- trace: (\S+) -->$", re.M)


def ler_anotacoes(texto: str) -> list[dict]:
    """[{trace_id, primeiro_erro, categoria}], com string vazia onde falta anotar."""
    partes = _TRACE.split(texto)
    anotacoes = []
    for trace_id, corpo in zip(partes[1::2], partes[2::2]):
        _, marcador, campos = corpo.rpartition("<!-- anotacao -->")
        if not marcador:
            raise ValueError(f"Trace {trace_id} está sem a linha <!-- anotacao -->")
        # O texto do erro pode ter mais de uma linha: vai até o campo categoria
        m = re.search(r"^- primeiro_erro:(.*?)^- categoria:(.*)", campos, re.M | re.S)
        if not m:
            raise ValueError(f"Trace {trace_id} está sem os campos primeiro_erro e categoria")
        erro, categoria = (" ".join(g.split()) for g in m.groups())
        anotacoes.append({"trace_id": trace_id, "primeiro_erro": erro, "categoria": categoria.lower()})
    return anotacoes


def contar(anotacoes: list[dict]) -> dict:
    feitas = [a for a in anotacoes if a["primeiro_erro"]]
    erros = [a for a in feitas if a["primeiro_erro"].lower().rstrip(".") != "ok"]
    grupos: dict[str, list[dict]] = defaultdict(list)
    for a in erros:
        if a["categoria"]:
            grupos[a["categoria"]].append(a)
    return {
        "total": len(anotacoes), "anotados": len(feitas), "ok": len(feitas) - len(erros),
        "sem_categoria": [a["trace_id"] for a in erros if not a["categoria"]],
        "categorias": sorted(grupos.items(), key=lambda g: (-len(g[1]), g[0])),
    }


def _celula(texto: str) -> str:
    return texto.replace("|", "\\|")


def ler_definicoes(bloco: str) -> dict[str, str]:
    definicoes = {}
    for linha in bloco.splitlines():
        celulas = [c.strip() for c in re.split(r"(?<!\\)\|", linha)[1:-1]]
        if len(celulas) == 5 and celulas[1] not in ("Definição", "---", DEFINIR):
            definicoes[celulas[0]] = celulas[1]
    return definicoes


def montar(c: dict, definicoes: dict[str, str]) -> str:
    linhas = [f"Anotados: {c['anotados']} de {c['total']} traces. Sem erro: {c['ok']}. "
              f"Com erro e ainda sem categoria: {len(c['sem_categoria'])}.", "",
              "| Modo de falha | Definição | Frequência | % dos anotados | Exemplo (trace) |", "| --- | --- | --- | --- | --- |"]
    for nome, itens in c["categorias"]:
        nome = _celula(nome)
        exemplo = f"{_celula(itens[0]['primeiro_erro'])} (`{itens[0]['trace_id']}`)"
        linhas.append(f"| {nome} | {definicoes.get(nome, DEFINIR)} | {len(itens)} | {len(itens) / c['anotados']:.0%} | {exemplo} |")
    linhas += ["", "### Top 5", ""]
    linhas += [f"{i}. **{nome}**: {len(itens)} de {c['anotados']}" for i, (nome, itens) in enumerate(c["categorias"][:5], 1)] \
        or ["_(faltam categorias anotadas)_"]
    return "\n".join(linhas)


def atualizar(relatorio: str, contagem: dict) -> str:
    antes, i, resto = relatorio.partition(INICIO)
    bloco, f, depois = resto.partition(FIM)
    if not (i and f):
        raise ValueError(f"Faltam os marcadores {INICIO} e {FIM} no relatório")
    return f"{antes}{INICIO}\n{montar(contagem, ler_definicoes(bloco))}\n{FIM}{depois}"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--anotacoes", type=Path, default=ANOTACOES)
    args = p.parse_args()
    if not args.anotacoes.exists():
        raise SystemExit("Sem arquivo de anotações. Rode antes: python -m evals.analise.exportar_traces")
    c = contar(ler_anotacoes(args.anotacoes.read_text()))
    if not c["anotados"]:
        raise SystemExit("Nenhum trace anotado ainda: preencha `primeiro_erro` no arquivo.")
    RELATORIO.write_text(atualizar(RELATORIO.read_text(), c))
    print(f"{c['anotados']}/{c['total']} anotados, {len(c['categorias'])} categorias em {RELATORIO.relative_to(ROOT)}")
    for t in c["sem_categoria"]:
        print(f"  sem categoria: {t}")


if __name__ == "__main__":
    main()
