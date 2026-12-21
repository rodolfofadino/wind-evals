"""Exporta traces do simulador para um arquivo Markdown que uma pessoa anota.

    python -m evals.analise.exportar_traces -n 50

Existe para a métrica nascer da falha observada: antes de criar evaluator, alguém
lê as conversas e escreve o primeiro erro de cada uma. O script só prepara a
leitura. Os campos `primeiro_erro` e `categoria` saem vazios de propósito.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from app.config import ROOT
from evals.traces import amostrar_por_persona, buscar_turnos, url_do_trace

ANOTACOES = ROOT / "evals" / "analise" / "anotacoes.md"

CABECALHO = """# Anotações da análise de erros

Para cada trace, preencha no fim da seção:

- `primeiro_erro`: só o primeiro erro, em texto livre. Sem erro, escreva `ok`.
- `categoria`: deixe para a segunda passada, depois de ler tudo.

Depois rode `python -m evals.analise.contar`. Não mexa nas linhas `<!-- trace: ... -->`
e `<!-- anotacao -->`.
"""


def _citar(texto: str) -> str:
    return "\n".join(f"> {linha}" for linha in texto.splitlines()) or "> (vazio)"


def _tools(chamadas: list[dict]) -> str:
    if not chamadas:
        return "_Nenhuma tool chamada._"
    partes = []
    for c in chamadas:
        args = json.dumps(c["arguments"], ensure_ascii=False)
        resultado = c["result"] if isinstance(c["result"], str) else json.dumps(c["result"], ensure_ascii=False, indent=1)
        partes.append(f"<details><summary><code>{c['name']}({args})</code></summary>\n\n```json\n{resultado}\n```\n\n</details>")
    return "\n\n".join(partes)


def formatar(turno: dict, numero: int, url: str) -> str:
    partes = [f"<!-- trace: {turno['trace_id']} -->", f"## {numero}. {turno['persona']}",
              f"[Abrir no Langfuse]({url}) · sessão `{turno['session_id']}` · hoje = {turno['data_hoje']}  \n"
              f"Barco: {turno['barco']}"]
    if turno["anteriores"]:
        antes = "\n\n".join(f"**Velejador:**\n\n{_citar(a['mensagem'])}\n\n{_tools(a['tool_calls'])}\n\n"
                            f"**Wind:**\n\n{_citar(a['resposta'])}" for a in turno["anteriores"])
        partes.append(f"<details><summary>Conversa anterior ({len(turno['anteriores'])} turnos)</summary>\n\n{antes}\n\n</details>")
    partes += [f"**Velejador:**\n\n{_citar(turno['mensagem'])}", f"**Tools:**\n\n{_tools(turno['tool_calls'])}",
               f"**Wind:**\n\n{_citar(turno['resposta'])}", "<!-- anotacao -->\n- primeiro_erro:\n- categoria:"]
    return "\n\n".join(partes)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-n", type=int, default=50)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--saida", type=Path, default=ANOTACOES)
    p.add_argument("--sobrescrever", action="store_true", help="apaga as anotações que já existem no arquivo")
    args = p.parse_args()

    if args.saida.exists() and not args.sobrescrever:
        raise SystemExit(f"{args.saida} já existe e pode ter anotações suas. Use --saida ou --sobrescrever.")
    turnos, incompletos = buscar_turnos()
    if incompletos:
        print(f"{incompletos} traces ignorados: a sessão tem turno sem resultado de tool, sem resposta ou com previsão ao vivo.")
    if not turnos:
        raise SystemExit("Nenhum trace completo do simulador. Rode antes: python -m simulator.run -n 100")
    amostra = amostrar_por_persona(turnos, args.n, args.seed)
    if len(amostra) < args.n:
        print(f"Aviso: pedi {args.n} traces e só há {len(amostra)}.")
    secoes = [formatar(t, i, url_do_trace(t["trace_id"])) for i, t in enumerate(amostra, 1)]
    args.saida.write_text("\n\n".join([CABECALHO.strip(), *secoes]) + "\n")
    print(f"{len(amostra)} traces de {len({t['persona'] for t in amostra})} personas em {args.saida}")


if __name__ == "__main__":
    main()
