"""Grava uma previsão REAL da Open-Meteo como fixture, para usar nos evals.

Uso:
    python scripts/gravar_previsao.py --nome sp_2027_01_20

Cria data/fixtures/previsoes/<nome>.json no mesmo formato das fixtures
sintéticas, com uma série por região. A Open-Meteo é gratuita para uso não
comercial: confira os termos antes de usar em outro contexto.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.tools import REGIOES, buscar_open_meteo  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nome", required=True, help="nome do cenário gravado")
    parser.add_argument("--dias", type=int, default=3)
    args = parser.parse_args()

    regioes = {}
    data_base = None
    for regiao, centro in REGIOES.items():
        serie = buscar_open_meteo(centro["lat"], centro["lon"], args.dias)
        regioes[regiao] = serie
        data_base = data_base or serie[0]["data_hora"][:10]

    doc = {
        "cenario": args.nome,
        "descricao": f"Previsão Open-Meteo gravada a partir de {data_base}",
        "data_base": data_base,
        "fonte": "open-meteo (forecast + marine)",
        "unidades": {"vento": "nós", "onda": "metros", "direcao": "graus, de onde vem"},
        "regioes": regioes,
    }
    destino = ROOT / "data" / "fixtures" / "previsoes" / f"{args.nome}.json"
    destino.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    print(f"Gravado em {destino}")


if __name__ == "__main__":
    main()
