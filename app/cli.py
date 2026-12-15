"""Chat no terminal com o Wind.

    wind --calado 1.6 --tipo "veleiro monocasco" --pes 30 --cenario frente_fria_sul
"""

from __future__ import annotations

import argparse
import uuid

from langfuse import get_client

from app.agent import Barco, Wind

AVISO = "Wind é material de estudo e não substitui carta náutica, Avisos aos Navegantes e previsão oficial."


def main() -> None:
    p = argparse.ArgumentParser(description="Chat com o Wind")
    p.add_argument("--nome", default="Meu barco")
    p.add_argument("--tipo", default="veleiro monocasco")
    p.add_argument("--pes", type=float, default=None)
    p.add_argument("--calado", type=float, default=None, help="calado em metros")
    p.add_argument("--cenario", default=None, help="cenário de previsão gravada (data/fixtures/previsoes)")
    args = p.parse_args()

    barco = Barco(args.nome, args.tipo, args.pes, args.calado)
    wind = Wind()
    historico: list = []
    session_id = f"cli-{uuid.uuid4().hex[:12]}"
    print(f"{AVISO}\nSessão {session_id}. Ctrl+D para sair.\n")
    try:
        while True:
            mensagem = input("você> ").strip()
            if not mensagem:
                continue
            turno = wind.responder(historico, mensagem, barco, session_id=session_id, cenario=args.cenario, tags=["cli"])
            print(f"\nwind> {turno.resposta}\n")
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        get_client().flush()


if __name__ == "__main__":
    main()
