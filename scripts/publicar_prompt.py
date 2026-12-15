"""Publica um arquivo de prompt no Prompt Management do Langfuse.

    python scripts/publicar_prompt.py prompts/wind-system.v1.md --label production

Cada execução cria uma versão nova do prompt `wind-system`. O label decide qual
versão o Wind usa (WIND_PROMPT_LABEL, padrão "production").
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from langfuse import get_client  # noqa: E402

from app.config import config  # noqa: E402


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("arquivo")
    p.add_argument("--label", action="append", default=None, help="pode repetir; padrão: production")
    p.add_argument("--mensagem", default=None, help="commit message da versão")
    args = p.parse_args()

    texto = Path(args.arquivo).read_text()
    langfuse = get_client()
    prompt = langfuse.create_prompt(
        name=config.prompt_name,
        prompt=texto,
        type="text",
        labels=args.label or ["production"],
        commit_message=args.mensagem or f"publicado de {args.arquivo}",
    )
    langfuse.flush()
    print(f"{config.prompt_name} v{prompt.version} publicado com labels {prompt.labels}")


if __name__ == "__main__":
    main()
