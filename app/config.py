"""Configuração lida do ambiente (.env)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIXTURES = DATA / "fixtures"
PROMPTS = ROOT / "prompts"

load_dotenv(ROOT / ".env")


@dataclass(frozen=True)
class Config:
    wind_provider: str = os.getenv("WIND_PROVIDER", "anthropic")
    wind_model: str = os.getenv("WIND_MODEL", "claude-sonnet-5-5")
    sim_provider: str = os.getenv("SIM_PROVIDER", "anthropic")
    sim_model: str = os.getenv("SIM_MODEL", "claude-haiku-5-5")
    judge_provider: str = os.getenv("WIND_JUDGE_PROVIDER", "openai")
    judge_model: str = os.getenv("WIND_JUDGE_MODEL", "gpt-5.4-mini")
    forecast_mode: str = os.getenv("WIND_FORECAST_MODE", "fixture")
    default_scenario: str = os.getenv("WIND_DEFAULT_SCENARIO", "nordeste_moderado")
    prompt_name: str = os.getenv("WIND_PROMPT_NAME", "wind-system")
    prompt_label: str = os.getenv("WIND_PROMPT_LABEL", "production")


config = Config()
