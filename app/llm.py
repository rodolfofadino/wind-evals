"""Adaptador fino para Anthropic e OpenAI, com tracing manual de generations.

O loop do agente fala um formato neutro de mensagens:
    {"role": "user", "content": str}
    {"role": "assistant", "content": str, "tool_calls": [{"id", "name", "arguments"}]}
    {"role": "tool", "tool_call_id": str, "name": str, "content": str}

Cada chamada vira uma observação "generation" no Langfuse com modelo, input,
output, uso de tokens e o prompt do Prompt Management ligado a ela. Escrever
isso à mão (em vez de usar um wrapper automático) é proposital: o blog mostra
exatamente o que vai para o trace.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from langfuse import get_client

import app.config  # noqa: F401  (carrega o .env)


@dataclass
class ToolCall:
    id: str
    name: str
    arguments: dict[str, Any]


@dataclass
class LLMResponse:
    text: str
    tool_calls: list[ToolCall] = field(default_factory=list)
    usage: dict[str, int] = field(default_factory=dict)


class LLM:
    def __init__(self, provider: str, model: str, max_tokens: int = 1500, temperature: float | None = None):
        self.provider = provider
        self.model = model
        self.max_tokens = max_tokens
        self.temperature = temperature
        if provider == "anthropic":
            import anthropic
            self._client = anthropic.Anthropic()
        elif provider == "openai":
            import openai
            self._client = openai.OpenAI()
        else:
            raise ValueError(f"Provider desconhecido: {provider}")

    # ------------------------------------------------------------ API pública

    def chat(
        self,
        system: str,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
        *,
        name: str = "llm",
        prompt: Any = None,
        trace: bool = True,
    ) -> LLMResponse:
        if not trace:
            return self._call(system, messages, tools)
        params = {"max_tokens": self.max_tokens}
        if self.temperature is not None:
            params["temperature"] = self.temperature
        with get_client().start_as_current_observation(
            name=name,
            as_type="generation",
            model=self.model,
            model_parameters=params,
            input=[{"role": "system", "content": system}, *messages],
            prompt=prompt,
        ) as gen:
            resposta = self._call(system, messages, tools)
            gen.update(
                output={"content": resposta.text, "tool_calls": [tc.__dict__ for tc in resposta.tool_calls]},
                usage_details=resposta.usage,
            )
            return resposta

    # ------------------------------------------------------------ provedores

    def _call(self, system, messages, tools) -> LLMResponse:
        if self.provider == "anthropic":
            return self._anthropic(system, messages, tools)
        return self._openai(system, messages, tools)

    def _anthropic(self, system, messages, tools) -> LLMResponse:
        convertidas: list[dict[str, Any]] = []
        for m in messages:
            if m["role"] == "user":
                convertidas.append({"role": "user", "content": m["content"]})
            elif m["role"] == "assistant":
                blocos: list[dict[str, Any]] = []
                if m.get("content"):
                    blocos.append({"type": "text", "text": m["content"]})
                for tc in m.get("tool_calls", []):
                    blocos.append({"type": "tool_use", "id": tc["id"], "name": tc["name"], "input": tc["arguments"]})
                convertidas.append({"role": "assistant", "content": blocos})
            elif m["role"] == "tool":
                bloco = {"type": "tool_result", "tool_use_id": m["tool_call_id"], "content": m["content"]}
                # resultados consecutivos de tools vão juntos numa única mensagem "user"
                if convertidas and convertidas[-1]["role"] == "user" and isinstance(convertidas[-1]["content"], list):
                    convertidas[-1]["content"].append(bloco)
                else:
                    convertidas.append({"role": "user", "content": [bloco]})

        kwargs: dict[str, Any] = {"model": self.model, "max_tokens": self.max_tokens, "system": system, "messages": convertidas}
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        if tools:
            kwargs["tools"] = [{"name": t["name"], "description": t["description"], "input_schema": t["parameters"]} for t in tools]

        r = self._client.messages.create(**kwargs)
        texto = "".join(b.text for b in r.content if b.type == "text")
        chamadas = [ToolCall(b.id, b.name, dict(b.input)) for b in r.content if b.type == "tool_use"]
        uso = {"input": r.usage.input_tokens, "output": r.usage.output_tokens}
        return LLMResponse(texto, chamadas, uso)

    def _openai(self, system, messages, tools) -> LLMResponse:
        convertidas: list[dict[str, Any]] = [{"role": "system", "content": system}]
        for m in messages:
            if m["role"] == "assistant":
                msg: dict[str, Any] = {"role": "assistant", "content": m.get("content") or None}
                if m.get("tool_calls"):
                    msg["tool_calls"] = [
                        {"id": tc["id"], "type": "function",
                         "function": {"name": tc["name"], "arguments": json.dumps(tc["arguments"], ensure_ascii=False)}}
                        for tc in m["tool_calls"]
                    ]
                convertidas.append(msg)
            elif m["role"] == "tool":
                convertidas.append({"role": "tool", "tool_call_id": m["tool_call_id"], "content": m["content"]})
            else:
                convertidas.append({"role": "user", "content": m["content"]})

        kwargs: dict[str, Any] = {"model": self.model, "messages": convertidas, "max_completion_tokens": self.max_tokens}
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        if tools:
            kwargs["tools"] = [{"type": "function", "function": t} for t in tools]

        r = self._client.chat.completions.create(**kwargs)
        escolha = r.choices[0].message
        chamadas = [
            ToolCall(tc.id, tc.function.name, json.loads(tc.function.arguments or "{}"))
            for tc in (escolha.tool_calls or [])
        ]
        uso = {"input": r.usage.prompt_tokens, "output": r.usage.completion_tokens} if r.usage else {}
        return LLMResponse(escolha.content or "", chamadas, uso)
