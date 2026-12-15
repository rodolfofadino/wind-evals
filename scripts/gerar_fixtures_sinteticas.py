"""Gera previsões e marés SINTÉTICAS para os evals.

Os números são inventados, mas plausíveis e determinísticos: servem para o Wind
e os evals rodarem de forma reprodutível desde o primeiro dia. Troque-os aos
poucos por respostas reais gravadas com `scripts/gravar_previsao.py` e por dados
das Tábuas das Marés (CHM).

Uso: python scripts/gerar_fixtures_sinteticas.py
"""

from __future__ import annotations

import json
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "data" / "fixtures"
DATA_BASE = date(2027, 1, 15)  # "hoje" no modo fixture
HORAS = [0, 6, 12, 18]

REGIOES = {
    "litoral-norte-sp": {"lat": -23.65, "lon": -45.20},
    "angra-paraty": {"lat": -23.15, "lon": -44.40},
    "baia-de-todos-os-santos": {"lat": -12.85, "lon": -38.60},
}

# (direção em graus de onde sopra, vento kt, rajada kt, onda m, período s, direção da onda)
# por dia (0, 1, 2); a mesma tupla vale para as 4 horas do dia, com pequena variação.
CENARIOS = {
    "nordeste_moderado": {
        "descricao": "Vento NE moderado, típico de tempo bom no Sudeste; leste na BTS.",
        "litoral-norte-sp": [(45, 14, 19, 1.2, 7, 90)] * 3,
        "angra-paraty": [(45, 11, 16, 0.6, 7, 120)] * 3,
        "baia-de-todos-os-santos": [(100, 13, 18, 1.0, 7, 110)] * 3,
    },
    "frente_fria_sul": {
        "descricao": "Pré-frontal NE no dia 0, entrada de frente fria com vento S/SW forte no dia 1, S moderado no dia 2.",
        "litoral-norte-sp": [(30, 16, 22, 1.3, 7, 90), (200, 24, 33, 2.8, 10, 190), (180, 15, 21, 2.2, 11, 180)],
        "angra-paraty": [(30, 12, 18, 0.7, 7, 120), (210, 22, 31, 2.0, 10, 200), (180, 14, 20, 1.5, 11, 190)],
        "baia-de-todos-os-santos": [(100, 12, 17, 1.0, 7, 110), (150, 16, 22, 1.6, 9, 150), (170, 18, 25, 2.0, 10, 170)],
    },
    "calmaria": {
        "descricao": "Vento fraco e variável, mar calmo.",
        "litoral-norte-sp": [(90, 4, 7, 0.5, 8, 150)] * 3,
        "angra-paraty": [(120, 3, 6, 0.3, 8, 160)] * 3,
        "baia-de-todos-os-santos": [(90, 5, 8, 0.6, 8, 110)] * 3,
    },
    "sudoeste_forte": {
        "descricao": "Pós-frontal com SW forte e persistente nos três dias.",
        "litoral-norte-sp": [(225, 25, 34, 2.6, 10, 200)] * 3,
        "angra-paraty": [(225, 22, 30, 1.8, 10, 210)] * 3,
        "baia-de-todos-os-santos": [(180, 17, 23, 1.8, 9, 170)] * 3,
    },
    "leste_fresco": {
        "descricao": "Leste fresco: ondulação entrando nas enseadas abertas para E.",
        "litoral-norte-sp": [(90, 18, 24, 1.8, 8, 100)] * 3,
        "angra-paraty": [(100, 14, 20, 1.0, 8, 120)] * 3,
        "baia-de-todos-os-santos": [(90, 18, 25, 1.6, 8, 100)] * 3,
    },
}

PORTOS_MARE = {
    # porto: (amplitude de sizígia aproximada em m, nível médio m, hora da 1ª preamar no dia 0)
    "sao_sebastiao": (1.1, 0.7, 3.2),
    "ubatuba": (1.1, 0.7, 3.0),
    "angra": (1.2, 0.7, 3.4),
    "paraty": (1.2, 0.7, 3.5),
    "salvador": (2.4, 1.3, 2.1),
}


def gerar_previsoes() -> None:
    destino = FIXTURES / "previsoes"
    destino.mkdir(parents=True, exist_ok=True)
    for nome, cenario in CENARIOS.items():
        regioes = {}
        for regiao in REGIOES:
            serie = []
            for dia, (direcao, vento, rajada, onda, periodo, dir_onda) in enumerate(cenario[regiao]):
                for i, hora in enumerate(HORAS):
                    ajuste = (-2, 0, 2, 0)[i]  # brisa um pouco mais forte à tarde
                    serie.append({
                        "data_hora": f"{DATA_BASE + timedelta(days=dia)}T{hora:02d}:00",
                        "vento_kt": max(0, vento + ajuste),
                        "rajada_kt": max(0, rajada + ajuste),
                        "direcao_vento_graus": direcao,
                        "onda_m": onda,
                        "periodo_onda_s": periodo,
                        "direcao_onda_graus": dir_onda,
                    })
            regioes[regiao] = serie
        doc = {
            "_aviso": "SINTÉTICO, gerado por scripts/gerar_fixtures_sinteticas.py. Não é previsão real.",
            "cenario": nome,
            "descricao": cenario["descricao"],
            "data_base": str(DATA_BASE),
            "fonte": "sintetico",
            "unidades": {"vento": "nós", "onda": "metros", "direcao": "graus, de onde vem"},
            "regioes": regioes,
        }
        (destino / f"{nome}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")


def gerar_mares() -> None:
    destino = FIXTURES / "mares"
    destino.mkdir(parents=True, exist_ok=True)
    meio_ciclo = 6.21  # horas entre preamar e baixa-mar (maré semidiurna)
    for porto, (amplitude, nivel, primeira) in PORTOS_MARE.items():
        eventos = []
        t = primeira
        tipo = "preamar"
        while t < 72:
            dia, horas = divmod(t, 24)
            instante = datetime.combine(DATA_BASE, datetime.min.time()) + timedelta(days=int(dia), hours=horas)
            altura = nivel + amplitude / 2 if tipo == "preamar" else max(0.0, nivel - amplitude / 2)
            eventos.append({"data_hora": instante.strftime("%Y-%m-%dT%H:%M"), "tipo": tipo, "altura_m": round(altura, 1)})
            tipo = "baixa-mar" if tipo == "preamar" else "preamar"
            t += meio_ciclo
        doc = {
            "_aviso": "SINTÉTICO. Substituir por dados das Tábuas das Marés (CHM) do porto.",
            "porto": porto,
            "data_base": str(DATA_BASE),
            "referencia": "nível de redução da carta",
            "eventos": eventos,
        }
        (destino / f"{porto}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    gerar_previsoes()
    gerar_mares()
    print(f"Fixtures em {FIXTURES}")
