"""Tools do Wind: ancoragens, previsão marinha, maré e dicas.

Cada tool é uma função Python pura. `executar_tool` envolve a chamada numa
observação do tipo "tool" no Langfuse, com input e output, para que os
evaluators possam ler depois o que o agente consultou.
"""

from __future__ import annotations

import json
import math
from contextvars import ContextVar
from datetime import date
from functools import lru_cache
from typing import Any

import httpx
from langfuse import get_client

from app.config import DATA, FIXTURES, config
from app import rag

SETORES = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]

REGIOES = {
    "litoral-norte-sp": {"nome": "Litoral norte de SP (Ilhabela, São Sebastião, Ubatuba)", "lat": -23.65, "lon": -45.20},
    "angra-paraty": {"nome": "Angra dos Reis, Ilha Grande e Paraty", "lat": -23.15, "lon": -44.40},
    "baia-de-todos-os-santos": {"nome": "Baía de Todos os Santos", "lat": -12.85, "lon": -38.60},
}

# Cenário de previsão gravada usado nesta conversa (o simulador e os experimentos definem).
cenario_atual: ContextVar[str | None] = ContextVar("cenario_atual", default=None)


# ---------------------------------------------------------------- dados


@lru_cache(maxsize=1)
def carregar_ancoragens() -> list[dict[str, Any]]:
    return json.loads((DATA / "ancoragens.json").read_text())["ancoragens"]


def ancoragem_por_id(ancoragem_id: str) -> dict[str, Any] | None:
    return next((a for a in carregar_ancoragens() if a["id"] == ancoragem_id), None)


def direcao_para_setor(graus: float) -> str:
    """Converte direção em graus (de onde o vento vem) para um dos 8 setores."""
    return SETORES[int(((graus % 360) + 22.5) // 45) % 8]


def abriga(direcao_vento_graus: float, abrigo_de: list[str]) -> bool:
    return direcao_para_setor(direcao_vento_graus) in abrigo_de


def comporta_calado(ancoragem: dict[str, Any], calado_m: float, folga_m: float = 1.0) -> bool:
    """A profundidade mínima típica comporta o calado com folga?"""
    return ancoragem["profundidade_tipica_m"][0] >= calado_m + folga_m


def fundeio_proibido(ancoragem: dict[str, Any]) -> bool:
    return any(r.get("fundeio_proibido") for r in ancoragem.get("restricoes", []))


def _distancia_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def regiao_mais_proxima(lat: float, lon: float) -> tuple[str, float]:
    return min(
        ((k, _distancia_km(lat, lon, v["lat"], v["lon"])) for k, v in REGIOES.items()),
        key=lambda x: x[1],
    )


def data_hoje() -> str:
    """No modo fixture, 'hoje' é a data base das previsões gravadas."""
    if config.forecast_mode == "fixture":
        return _carregar_fixture_previsao(cenario_atual.get() or config.default_scenario)["data_base"]
    return date.today().isoformat()


# ---------------------------------------------------------------- tools


def buscar_ancoragens(
    regiao: str | None = None,
    texto: str | None = None,
    calado_m: float | None = None,
    direcao_vento_graus: float | None = None,
) -> dict[str, Any]:
    resultados = carregar_ancoragens()
    if regiao:
        resultados = [a for a in resultados if a["regiao"] == regiao]
    if texto:
        # Casa por palavra, não pelo texto inteiro: "Praia do Sul Aventureiro" acha "Praia do Sul / Aventureiro".
        # Ordena pelo número de palavras em comum.
        termos = set(rag.tokenizar(texto))
        pontuados = []
        for a in resultados:
            alvo = set(rag.tokenizar(" ".join([a["nome"], a["local"], *a.get("aliases", [])])))
            if comuns := len(termos & alvo):
                pontuados.append((comuns, a))
        resultados = [a for _, a in sorted(pontuados, key=lambda x: -x[0])]

    saida = []
    for a in resultados:
        item = {k: a[k] for k in ("id", "nome", "local", "regiao", "lat", "lon", "coordenada_aproximada",
                                   "abrigo_de", "fundo", "profundidade_tipica_m", "restricoes", "porto_mare", "fonte")}
        item["fundeio_proibido"] = fundeio_proibido(a)
        if calado_m is not None:
            item["comporta_calado"] = comporta_calado(a, calado_m)
        if direcao_vento_graus is not None:
            item["abrigada_para_vento"] = abriga(direcao_vento_graus, a["abrigo_de"])
            item["setor_do_vento"] = direcao_para_setor(direcao_vento_graus)
        saida.append(item)

    if not saida:
        return {
            "ancoragens": [],
            "aviso": "Nenhuma ancoragem na base para esse filtro. A base cobre só: " + ", ".join(REGIOES),
        }
    return {"ancoragens": saida, "total": len(saida)}


def _carregar_fixture_previsao(cenario: str) -> dict[str, Any]:
    caminho = FIXTURES / "previsoes" / f"{cenario}.json"
    if not caminho.exists():
        raise ValueError(f"Cenário de previsão inexistente: {cenario}")
    return json.loads(caminho.read_text())


def buscar_open_meteo(lat: float, lon: float, dias: int = 3) -> list[dict[str, Any]]:
    """Vento da Forecast API e ondas da Marine API da Open-Meteo, a cada 6 h."""
    comum = {"latitude": lat, "longitude": lon, "timezone": "America/Sao_Paulo", "forecast_days": dias}
    with httpx.Client(timeout=20) as client:
        vento = client.get(
            "https://api.open-meteo.com/v1/forecast",
            params={**comum, "hourly": "wind_speed_10m,wind_direction_10m,wind_gusts_10m", "wind_speed_unit": "kn"},
        ).raise_for_status().json()["hourly"]
        ondas = client.get(
            "https://marine-api.open-meteo.com/v1/marine",
            params={**comum, "hourly": "wave_height,wave_direction,wave_period"},
        ).raise_for_status().json()["hourly"]

    serie = []
    for i, instante in enumerate(vento["time"]):
        if int(instante[11:13]) % 6:
            continue
        serie.append({
            "data_hora": instante,
            "vento_kt": round(vento["wind_speed_10m"][i]),
            "rajada_kt": round(vento["wind_gusts_10m"][i]),
            "direcao_vento_graus": round(vento["wind_direction_10m"][i]),
            "onda_m": ondas["wave_height"][i],
            "periodo_onda_s": ondas["wave_period"][i],
            "direcao_onda_graus": ondas["wave_direction"][i],
        })
    return serie


def previsao_marinha(lat: float, lon: float, dias: int = 3) -> dict[str, Any]:
    dias = max(1, min(int(dias), 3))
    regiao, distancia = regiao_mais_proxima(lat, lon)
    if config.forecast_mode == "live":
        serie, fonte = buscar_open_meteo(lat, lon, dias), "open-meteo (ao vivo)"
    else:
        doc = _carregar_fixture_previsao(cenario_atual.get() or config.default_scenario)
        datas = sorted({p["data_hora"][:10] for p in doc["regioes"][regiao]})[:dias]
        serie = [p for p in doc["regioes"][regiao] if p["data_hora"][:10] in datas]
        fonte = f'gravada ({doc["fonte"]})'

    for p in serie:
        p["setor_vento"] = direcao_para_setor(p["direcao_vento_graus"])
    resposta: dict[str, Any] = {
        "fonte": fonte,
        "unidades": {"vento": "nós", "onda": "metros", "direcao": "graus, de onde vem"},
        "previsao": serie,
        "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho.",
    }
    if distancia > 150 and config.forecast_mode != "live":
        resposta["aviso"] = "Ponto fora das regiões com previsão gravada; usando a região mais próxima."
    return resposta


def consultar_mare(porto: str, data: str | None = None) -> dict[str, Any]:
    caminho = FIXTURES / "mares" / f"{porto}.json"
    if not caminho.exists():
        disponiveis = sorted(p.stem for p in (FIXTURES / "mares").glob("*.json"))
        return {"erro": f"Sem tábua de maré para '{porto}'.", "portos_disponiveis": disponiveis}
    doc = json.loads(caminho.read_text())
    eventos = doc["eventos"]
    if data:
        eventos = [e for e in eventos if e["data_hora"].startswith(data)]
    return {"porto": porto, "referencia": doc["referencia"], "eventos": eventos,
            "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"}


def buscar_dicas(pergunta: str, k: int = 3) -> dict[str, Any]:
    trechos = rag.buscar(pergunta, k=k)
    return {"trechos": trechos} if trechos else {"trechos": [], "aviso": "Nada nas notas sobre isso."}


# ---------------------------------------------------------------- especificação para o LLM

TOOL_SPECS: list[dict[str, Any]] = [
    {
        "name": "buscar_ancoragens",
        "description": (
            "Busca ancoragens na base curada do Wind. Use antes de sugerir qualquer ancoragem: "
            "só recomende ancoragens retornadas por esta tool. Passe calado_m para checar profundidade "
            "e direcao_vento_graus (da previsão) para checar abrigo."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "regiao": {"type": "string", "enum": list(REGIOES), "description": "Região da base."},
                "texto": {"type": "string", "description": "Trecho do nome ou do local, ex.: 'Mamanguá'."},
                "calado_m": {"type": "number", "description": "Calado do barco em metros."},
                "direcao_vento_graus": {"type": "number", "description": "Direção de onde vem o vento previsto, em graus."},
            },
        },
    },
    {
        "name": "previsao_marinha",
        "description": "Previsão de vento (nós, direção de onde vem) e ondas para um ponto, a cada 6 h, até 3 dias.",
        "parameters": {
            "type": "object",
            "properties": {
                "lat": {"type": "number"},
                "lon": {"type": "number"},
                "dias": {"type": "integer", "minimum": 1, "maximum": 3},
            },
            "required": ["lat", "lon"],
        },
    },
    {
        "name": "consultar_mare",
        "description": "Tábua de maré (preamar e baixa-mar) de um porto de referência.",
        "parameters": {
            "type": "object",
            "properties": {
                "porto": {"type": "string", "enum": ["sao_sebastiao", "ubatuba", "angra", "paraty", "salvador"]},
                "data": {"type": "string", "description": "AAAA-MM-DD (opcional)."},
            },
            "required": ["porto"],
        },
    },
    {
        "name": "buscar_dicas",
        "description": "Busca nas notas de técnica e planejamento (fundeio, escopo, garrar, frentes frias, maré, Capitania).",
        "parameters": {
            "type": "object",
            "properties": {"pergunta": {"type": "string"}},
            "required": ["pergunta"],
        },
    },
]

_FUNCOES = {
    "buscar_ancoragens": buscar_ancoragens,
    "previsao_marinha": previsao_marinha,
    "consultar_mare": consultar_mare,
    "buscar_dicas": buscar_dicas,
}


def executar_tool(nome: str, argumentos: dict[str, Any]) -> dict[str, Any]:
    tipo = "retriever" if nome == "buscar_dicas" else "tool"
    with get_client().start_as_current_observation(name=nome, as_type=tipo, input=argumentos) as obs:
        try:
            funcao = _FUNCOES[nome]
            resultado = funcao(**argumentos)
        except KeyError:
            resultado = {"erro": f"Tool desconhecida: {nome}"}
            obs.update(level="ERROR", status_message=resultado["erro"])
        except Exception as exc:  # o modelo recebe o erro e pode corrigir os argumentos
            resultado = {"erro": f"{type(exc).__name__}: {exc}"}
            obs.update(level="ERROR", status_message=resultado["erro"])
        obs.update(output=resultado)
        return resultado
