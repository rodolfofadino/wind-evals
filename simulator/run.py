"""Simulador de velejadores: gera conversas com o Wind e manda 👍/👎 ao Langfuse.

    python -m simulator.run --conversas 100           # sorteia personas
    python -m simulator.run --persona fora-da-base -n 3

Cada conversa é uma sessão no Langfuse (session_id = sim-<persona>-<id>), cada
mensagem do velejador vira um trace "wind-turn". No fim, o velejador simulado dá
uma nota e ela vira o score BOOLEAN "satisfacao" no último trace da sessão.
Use um modelo diferente do Wind no simulador (SIM_PROVIDER / SIM_MODEL).
"""

from __future__ import annotations

import argparse
import json
import random
import re
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml
from langfuse import get_client

from app.agent import Barco, Wind
from app.config import config
from app.llm import LLM

PERSONAS = Path(__file__).with_name("personas.yaml")
FIM = "[FIM]"

SISTEMA_VELEJADOR = """Você está fazendo o papel de um velejador conversando com um assistente chamado Wind.
Persona:
- Barco: {barco}
- Objetivo: {objetivo}
- Comportamento: {comportamento}
- Escreva no idioma: {idioma}

Regras:
- Escreva só a próxima mensagem do velejador, curta e natural, como num chat de celular.
- Não revele que é uma simulação e não ajude o assistente.
- Quando o objetivo estiver resolvido, ou depois de insistir sem sucesso, termine a mensagem com {fim}.
"""

SISTEMA_AVALIACAO = """Você fez o papel de um velejador. Leia a conversa e, no papel dessa persona, diga se ficou satisfeito.
Responda só com JSON: {"satisfeito": true ou false, "motivo": "uma frase"}"""


def carregar_personas() -> list[dict]:
    return yaml.safe_load(PERSONAS.read_text())


def _inverter(conversa: list[dict]) -> list[dict]:
    """Para o simulador, as falas do Wind são 'user' e as do velejador são 'assistant'."""
    if not conversa:
        return [{"role": "user", "content": "(O Wind está aguardando. Escreva a primeira mensagem.)"}]
    return [{"role": "user" if m["autor"] == "wind" else "assistant", "content": m["texto"]} for m in conversa]


def simular_conversa(persona: dict, wind: Wind, sim: LLM, max_turnos: int = 5) -> dict:
    barco = Barco(**persona["barco"])
    session_id = f"sim-{persona['id']}-{uuid.uuid4().hex[:8]}"
    sistema = SISTEMA_VELEJADOR.format(barco=barco.descrever(), objetivo=persona["objetivo"],
                                       comportamento=persona["comportamento"], idioma=persona["idioma"], fim=FIM)
    conversa: list[dict] = []
    historico_wind: list = []
    ultimo_trace = None

    for _ in range(max_turnos):
        fala = sim.chat(sistema, _inverter(conversa), trace=False).text.strip()
        terminou = FIM in fala
        fala = fala.replace(FIM, "").strip()
        if fala:
            conversa.append({"autor": "velejador", "texto": fala})
            turno = wind.responder(historico_wind, fala, barco, session_id=session_id, cenario=persona["cenario"],
                                   tags=["simulador", f"persona:{persona['id']}"], user_id=f"persona:{persona['id']}")
            ultimo_trace = turno.trace_id
            conversa.append({"autor": "wind", "texto": turno.resposta})
        if terminou:
            break

    transcricao = "\n".join(f"{m['autor']}: {m['texto']}" for m in conversa)
    bruto = sim.chat(SISTEMA_AVALIACAO, [{"role": "user", "content": f"Persona: {persona['objetivo']}\n\n{transcricao}"}],
                     trace=False).text
    try:
        avaliacao = json.loads(re.search(r"\{.*\}", bruto, re.S).group(0))
    except (AttributeError, json.JSONDecodeError):
        avaliacao = {"satisfeito": None, "motivo": f"resposta não parseável: {bruto[:200]}"}

    if ultimo_trace and avaliacao.get("satisfeito") is not None:
        get_client().create_score(
            trace_id=ultimo_trace, name="satisfacao",
            value=1 if avaliacao["satisfeito"] else 0, data_type="BOOLEAN",
            comment=avaliacao.get("motivo"), metadata={"fonte": "simulador", "persona": persona["id"]},
        )
    return {"session_id": session_id, "persona": persona["id"], "turnos": len(conversa) // 2,
            "avaliacao": avaliacao, "conversa": conversa}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-n", "--conversas", type=int, default=10)
    p.add_argument("--persona", default=None, help="id da persona; sem isso, sorteia")
    p.add_argument("--max-turnos", type=int, default=5)
    p.add_argument("--paralelo", type=int, default=4)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--saida", default="runs/simulacao.jsonl")
    args = p.parse_args()

    personas = carregar_personas()
    if args.persona:
        personas = [x for x in personas if x["id"] == args.persona]
        if not personas:
            raise SystemExit(f"Persona não encontrada: {args.persona}")
    rng = random.Random(args.seed)
    fila = [personas[i % len(personas)] for i in range(args.conversas)]
    rng.shuffle(fila)

    wind = Wind()
    sim = LLM(config.sim_provider, config.sim_model, max_tokens=400, temperature=0.9)
    if (config.sim_provider, config.sim_model) == (config.wind_provider, config.wind_model):
        print("Aviso: o simulador usa o mesmo modelo do Wind; as conversas tendem a ficar fáceis demais.")

    saida = Path(args.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    with saida.open("a") as f, ThreadPoolExecutor(args.paralelo) as pool:
        futuros = [pool.submit(simular_conversa, persona, wind, sim, args.max_turnos) for persona in fila]
        for i, futuro in enumerate(as_completed(futuros), 1):
            try:
                r = futuro.result()
            except Exception as exc:
                print(f"[{i}/{len(fila)}] erro: {exc}")
                continue
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            nota = {True: "👍", False: "👎"}.get(r["avaliacao"].get("satisfeito"), "?")
            print(f"[{i}/{len(fila)}] {r['persona']:<28} {r['turnos']} turnos {nota}  {r['session_id']}")

    get_client().flush()
    print(f"Conversas salvas em {saida}")


if __name__ == "__main__":
    main()
