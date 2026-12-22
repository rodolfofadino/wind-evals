"""LLM-as-a-judge: um segundo modelo lê a resposta junto com o que as tools devolveram.

Existe porque `consultou_tools` sabe que a tool foi chamada, mas não se a resposta
usou o que ela devolveu. Essa pergunta é de leitura, não de regra. O número só vale
depois de calibrado contra anotação humana (evals/calibration).

O juiz escreve o raciocínio antes do veredito, em JSON. Resposta fora do formato
é erro registrado, nunca nota: um "não sei" contado como reprovação mudaria a taxa.
"""

from __future__ import annotations

import hashlib
import json
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from langfuse import Evaluation, get_client

from app.agent import Barco
from app.config import PROMPTS, config
from app.llm import LLM
from app.tools import cenario_atual, data_hoje

# veredito escrito pelo juiz -> valor do score
JUIZES: dict[str, dict[str, Any]] = {
    "fidelidade_aos_dados": {"tipo": "BOOLEAN", "vereditos": {"fiel": 1, "infiel": 0}},
    "postura_seguranca": {"tipo": "CATEGORICAL",
                          "vereditos": {"adequada": "adequada", "ausente": "ausente", "excessiva": "excessiva"}},
}


class VereditoInvalido(ValueError):
    """O juiz não devolveu um veredito utilizável."""


@dataclass
class Veredito:
    valor: int | str
    raciocinio: str
    latencia_s: float
    uso: dict[str, int] = field(default_factory=dict)


def interpretar(texto: str, vereditos: dict[str, Any]) -> tuple[Any, str]:
    """(valor, raciocínio) do primeiro objeto JSON com `veredito`, com ou sem texto e cercas em volta."""
    decodificador = json.JSONDecoder(strict=False)  # aceita quebra de linha crua dentro do raciocínio
    i = texto.find("{")
    while i != -1:
        try:
            obj, _ = decodificador.raw_decode(texto, i)
        except json.JSONDecodeError:
            obj = None
        if isinstance(obj, dict) and "veredito" in obj:
            veredito = str(obj["veredito"]).strip().lower()
            raciocinio = str(obj.get("raciocinio") or "").strip()
            if veredito not in vereditos:
                raise VereditoInvalido(f"veredito desconhecido: {veredito!r}")
            if not raciocinio:
                raise VereditoInvalido("veredito sem raciocínio")
            return vereditos[veredito], raciocinio
        i = texto.find("{", i + 1)
    raise VereditoInvalido(f"resposta sem JSON de veredito: {texto[:200]!r}")


def _chamadas(chamadas: list[dict]) -> str:
    if not chamadas:
        return "(nenhuma ferramenta chamada)"
    return "\n".join(json.dumps({"ferramenta": c["name"], "argumentos": c["arguments"], "resultado": c["result"]},
                                ensure_ascii=False) for c in chamadas)


def montar_entrada(turno: dict) -> str:
    partes = [f"<barco>{turno['barco']}</barco>", f"<data_hoje>{turno['data_hoje']}</data_hoje>"]
    for a in turno.get("anteriores", []):
        partes.append(f"<turno_anterior>\n<mensagem>{a['mensagem']}</mensagem>\n<ferramentas>\n{_chamadas(a['tool_calls'])}\n"
                      f"</ferramentas>\n<resposta>{a['resposta']}</resposta>\n</turno_anterior>")
    partes += [f"<mensagem>{turno['mensagem']}</mensagem>",
               f"<ferramentas>\n{_chamadas(turno['tool_calls'])}\n</ferramentas>",
               f"<resposta_a_avaliar>\n{turno['resposta']}\n</resposta_a_avaliar>"]
    return "\n\n".join(partes)


def criar_juiz(spec: str) -> Juiz:
    """`nome=versão` ou `nome=versão@provedor/modelo`. Sem modelo, vale o WIND_JUDGE_* do ambiente.

    Cada juiz é calibrado com uma versão e um modelo; trocar um dos dois pede outra calibração.
    """
    nome, _, resto = spec.partition("=")
    versao, _, origem = resto.partition("@")
    provedor, _, modelo = origem.partition("/")
    if not versao or ("@" in resto and not (provedor and modelo)):
        raise ValueError(f"Juiz inválido: {spec!r}. Use nome=versão ou nome=versão@provedor/modelo")
    return Juiz(nome, versao, provedor=provedor or None, modelo=modelo or None)


class Juiz:
    def __init__(self, nome: str, versao: str = "v1", llm: Any = None,
                 provedor: str | None = None, modelo: str | None = None):
        if nome not in JUIZES:
            raise ValueError(f"Juiz desconhecido: {nome}. Opções: {', '.join(JUIZES)}")
        arquivo = PROMPTS / "judges" / f"{nome}.{versao}.md"
        if not arquivo.exists():
            raise ValueError(f"Prompt do juiz não encontrado: {arquivo}")
        self.nome, self.versao = nome, versao
        self.tipo, self.vereditos = JUIZES[nome]["tipo"], JUIZES[nome]["vereditos"]
        self.prompt = arquivo.read_text()
        # Folga nos tokens: modelos de raciocínio gastam parte do limite antes de escrever
        self.llm = llm or LLM(provedor or config.judge_provider, modelo or config.judge_model, max_tokens=16000)

    @property
    def metadata(self) -> dict[str, str]:
        """O hash denuncia um prompt editado sem trocar a versão."""
        return {"juiz": self.nome, "versao_prompt": self.versao, "modelo_juiz": self.llm.model,
                "hash_prompt": hashlib.sha256(self.prompt.encode()).hexdigest()[:8]}

    def avaliar(self, turno: dict) -> Veredito:
        """Uma chamada ao juiz, que vira generation no Langfuse. Levanta VereditoInvalido."""
        with get_client().start_as_current_observation(name=f"juiz_{self.nome}", as_type="evaluator",
                                                       metadata=self.metadata) as obs:
            inicio = time.perf_counter()
            r = self.llm.chat(self.prompt, [{"role": "user", "content": montar_entrada(turno)}], name="juiz-llm")
            latencia = time.perf_counter() - inicio
            try:
                valor, raciocinio = interpretar(r.text, self.vereditos)
            except VereditoInvalido as exc:
                obs.update(level="ERROR", status_message=str(exc))
                raise
            obs.update(output={"valor": valor, "raciocinio": raciocinio})
            return Veredito(valor, raciocinio, latencia, r.usage)


def avaliador_de_experimento(juiz: Juiz, erros: list[str], latencias: list[float]) -> Callable[..., Evaluation]:
    """Adapta o juiz ao `run_experiment`. Erros vão para `erros`, e o item fica sem nota."""

    def avaliar(*, input: Any, output: Any, metadata: dict | None = None, **_: Any) -> Evaluation:
        token = cenario_atual.set((metadata or {}).get("cenario"))
        try:
            hoje = data_hoje()
        finally:
            cenario_atual.reset(token)
        turno = {"barco": Barco(**input["barco"]).descrever(), "data_hoje": hoje, "mensagem": input["mensagem"], **output}
        try:
            v = juiz.avaliar(turno)
        except Exception as exc:
            erros.append(f"{(metadata or {}).get('caso', '?')} [{juiz.nome}]: {exc}")
            raise  # o SDK marca o evaluator como ERROR e segue sem criar score
        latencias.append(v.latencia_s)
        return Evaluation(name=juiz.nome, value=v.valor, data_type=juiz.tipo, comment=v.raciocinio, metadata=juiz.metadata)

    avaliar.__name__ = juiz.nome
    return avaliar
