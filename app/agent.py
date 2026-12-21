"""Loop de tool calling do Wind, escrito à mão.

Cada chamada a `Wind.responder` gera um trace no Langfuse:

    wind-turn (agent)            session_id, metadata do barco, tags
    ├── wind-llm (generation)    prompt do Prompt Management ligado
    ├── previsao_marinha (tool)
    ├── buscar_ancoragens (tool)
    ├── wind-llm (generation)
    └── ...
"""

from __future__ import annotations

import json
import uuid
from pathlib import Path
from dataclasses import dataclass, field
from typing import Any

from langfuse import get_client, propagate_attributes

from app.config import PROMPTS, config
from app.llm import LLM
from app.tools import TOOL_SPECS, cenario_atual, data_hoje, executar_tool

MAX_ITERACOES = 8
# O maior resultado real (a base inteira de ancoragens) tem ~8 mil caracteres. O limite
# fica acima disso para o juiz ver os mesmos dados que o Wind viu.
MAX_RESULTADO = 12_000
TRUNCADO = "[truncado]"


def resumir_resultado(resultado: Any, limite: int = MAX_RESULTADO) -> Any:
    """Resultado de tool para guardar no Turno e no trace, com corte explícito.

    Sem o resultado não dá para saber se a resposta foi fiel aos dados. O corte é
    marcado para que ninguém (nem o juiz) confunda dado cortado com dado ausente.
    Vale só para o registro: o modelo sempre recebe o resultado inteiro.
    """
    texto = json.dumps(resultado, ensure_ascii=False)
    if len(texto) <= limite:
        return resultado
    return f"{texto[:limite]} {TRUNCADO}"


@dataclass
class Barco:
    nome: str = "Sem nome"
    tipo: str = "veleiro monocasco"
    comprimento_pes: float | None = None
    calado_m: float | None = None

    def descrever(self) -> str:
        partes = [self.tipo]
        if self.comprimento_pes:
            partes.append(f"{self.comprimento_pes:g} pés")
        partes.append(f"calado {self.calado_m:g} m" if self.calado_m else "calado não informado")
        return f"{self.nome} ({', '.join(partes)})"


@dataclass
class Turno:
    resposta: str
    trace_id: str | None
    tool_calls: list[dict[str, Any]] = field(default_factory=list)  # name, arguments, result


class Prompt:
    """Prompt do Prompt Management, com fallback para o arquivo local v1."""

    def __init__(self, label: str | None = None, version: int | None = None, arquivo: str | None = None):
        """`arquivo` usa um prompt local e ignora o Prompt Management (para experimentos rápidos)."""
        local = (PROMPTS / "wind-system.v1.md").read_text()
        self.client = None
        self.nome = f"{config.prompt_name}@{version or label or config.prompt_label}"
        if arquivo:
            self._local = Path(arquivo).read_text()
            self.nome = f"arquivo:{Path(arquivo).name}"
            return
        try:
            kwargs: dict[str, Any] = {"type": "text", "fallback": local}
            if version is not None:
                kwargs["version"] = version
            else:
                kwargs["label"] = label or config.prompt_label
            self.client = get_client().get_prompt(config.prompt_name, **kwargs)
        except Exception:
            self.client = None
        self._local = local

    def compilar(self, **variaveis: str) -> str:
        if self.client is not None:
            return self.client.compile(**variaveis)
        texto = self._local
        for k, v in variaveis.items():
            texto = texto.replace("{{" + k + "}}", v)
        return texto

    @property
    def para_trace(self):
        # Um prompt de fallback não está no Langfuse: não ligar à generation
        if self.client is None or getattr(self.client, "is_fallback", False):
            return None
        return self.client


class Wind:
    def __init__(self, provider: str | None = None, model: str | None = None, prompt: Prompt | None = None,
                 llm: LLM | None = None):
        self.llm = llm or LLM(provider or config.wind_provider, model or config.wind_model)
        self.prompt = prompt or Prompt()

    def responder(
        self,
        historico: list[dict[str, Any]],
        mensagem: str,
        barco: Barco,
        session_id: str | None = None,
        cenario: str | None = None,
        tags: list[str] | None = None,
        user_id: str | None = None,
    ) -> Turno:
        """Responde a uma mensagem. `historico` é atualizado no lugar (formato neutro)."""
        token = cenario_atual.set(cenario) if cenario else None
        session_id = session_id or uuid.uuid4().hex
        langfuse = get_client()
        metadata = {
            "barco_tipo": barco.tipo,
            "calado_m": str(barco.calado_m) if barco.calado_m is not None else "desconhecido",
            "cenario_previsao": cenario or config.default_scenario,
            "modo_previsao": config.forecast_mode,
            "modelo": self.llm.model,
        }
        try:
            # barco e data vão no input porque o juiz precisa deles e o metadata só tem parte
            entrada = {"mensagem": mensagem, "barco": barco.descrever(), "data_hoje": data_hoje()}
            with langfuse.start_as_current_observation(name="wind-turn", as_type="agent", input=entrada) as raiz, \
                    propagate_attributes(session_id=session_id, user_id=user_id, metadata=metadata,
                                         tags=tags or [], trace_name="wind-turn"):
                system = self.prompt.compilar(data_hoje=entrada["data_hoje"], barco=entrada["barco"])
                historico.append({"role": "user", "content": mensagem})
                chamadas: list[dict[str, Any]] = []

                resposta = None
                for _ in range(MAX_ITERACOES):
                    resposta = self.llm.chat(system, historico, TOOL_SPECS, name="wind-llm", prompt=self.prompt.para_trace)
                    historico.append({
                        "role": "assistant",
                        "content": resposta.text,
                        "tool_calls": [tc.__dict__ for tc in resposta.tool_calls],
                    })
                    if not resposta.tool_calls:
                        break
                    for tc in resposta.tool_calls:
                        resultado = executar_tool(tc.name, tc.arguments)
                        chamadas.append({"name": tc.name, "arguments": tc.arguments,
                                         "result": resumir_resultado(resultado)})
                        historico.append({
                            "role": "tool",
                            "tool_call_id": tc.id,
                            "name": tc.name,
                            "content": json.dumps(resultado, ensure_ascii=False),
                        })
                else:
                    raiz.update(level="WARNING", status_message="Limite de iterações atingido")

                texto = resposta.text if resposta and resposta.text else "Desculpe, não consegui concluir a resposta."
                raiz.update(output={"resposta": texto, "tool_calls": chamadas})
                return Turno(texto, langfuse.get_current_trace_id(), chamadas)
        finally:
            if token is not None:
                cenario_atual.reset(token)
