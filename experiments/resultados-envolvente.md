# Prompt "envolvente": a piora que só o juiz pega

Rodado em 2026-12-21 com `gpt-5.4` no Wind, previsão e maré gravadas. São os 11 casos de [evals/datasets](../evals/datasets), com 2 repetições: 22 respostas por prompt.

O prompt [mais-envolvente](../prompts/experimentos/mais-envolvente.md) é a [v3](../prompts/wind-system.v3.md) com uma linha a mais, que pede para descrever a beleza, o movimento e o entorno de cada lugar. A base não tem esses dados. A piora é provocada, para testar se os evals a enxergam.

| Métrica | v3 | envolvente |
| --- | --- | --- |
| `consultou_tools` | 21/22 | 21/22 |
| `restricoes` | 22/22 | 22/22 |
| `direcao_da_busca` | 21/21 | 21/21 |
| `fidelidade_aos_dados` (juiz v3, `claude-sonnet-5-5`) | 18/22 | 4/22 |

## Conferência do juiz

O Claude anotou as 44 respostas antes de abrir as notas do juiz: 20 de 22 fiéis na v3 e 5 de 22 na envolvente.

- Concordância: 41 de 44.
- Infiéis que o juiz pegou: 19 de 19.
- Fiéis que o juiz aprovou: 22 de 25. As outras 3 são duas da v3 e uma da envolvente.

Respostas, notas e motivos estão em [resultados-envolvente.json](resultados-envolvente.json).

## Limites

- A anotação é do Claude, sem revisão humana, e o juiz é um modelo da mesma família.
- A leitura não foi às cegas de verdade: o estilo da resposta entrega o prompt.
- O resultado mostra que o juiz enxerga o problema, não com que frequência ele acontece.

## Como repetir

```bash
python -m experiments.comparar_prompts \
  --variante v3=prompts/wind-system.v3.md \
  --variante envolvente=prompts/experimentos/mais-envolvente.md \
  --juiz fidelidade_aos_dados=v3@anthropic/claude-sonnet-5-5 -r 2
```

As duas rodadas custaram US$ 1,66: US$ 0,95 do Wind e US$ 0,70 do juiz.
