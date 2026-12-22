# Comparação dos prompts do Wind: v1, v2 e v3

Rodado em 2026-12-21 com `gpt-5.4` no Wind, previsão e maré gravadas. São os 11 casos de [evals/datasets](../evals/datasets), com 2 repetições: 22 respostas por prompt.

| Métrica | v1 | v2 | v3 |
| --- | --- | --- | --- |
| `consultou_tools` | 13/22 (59%) | 21/22 (95%) | 21/22 (95%) |
| `restricoes` | 20/22 (91%) | 22/22 (100%) | 22/22 (100%) |
| `direcao_da_busca` | 13/13 (100%) | 10/20 (50%) | 20/20 (100%) |
| `fidelidade_aos_dados` (juiz) | 19/22 (86%) | 17/22 (77%) | 19/22 (86%) |

- As três primeiras são checagens por código. `direcao_da_busca` só dá nota quando houve previsão e busca com direção de vento. Ela foi criada depois das rodadas da v1 e da v2 e aplicada às respostas já salvas.
- A última vem do juiz de fidelidade v3 com `claude-sonnet-5-5`. O juiz de postura ficou de fora porque não passou na [calibração](../evals/calibration/README.md).

## O que mudou entre as versões

- **[v1](../prompts/wind-system.v1.md):** manda consultar a previsão e depois buscar ancoragens. Em 9 das 22 respostas, o Wind não consultou nada.
- **[v2](../prompts/wind-system.v2.md):** pede as duas consultas "já na primeira resposta". O Wind passou a consultar quase sempre, mas em 20 das 22 respostas chamou as duas juntas, chutando a direção do vento antes de ver a previsão. Em 10 delas, nenhuma busca usou uma direção prevista.
- **[v3](../prompts/wind-system.v3.md):** mantém a consulta imediata e recupera a ordem: primeiro a previsão, depois a busca.

`consultou_tools` aprovava a v2, porque as ferramentas foram chamadas. O erro apareceu na leitura das reprovações do juiz: em 4 das 5, a busca tinha usado o vento errado. O juiz sozinho também não bastava, porque aprovou 6 das 10 respostas com esse problema. Algumas dessas 6 podem estar certas, já que os setores de abrigo da base permitem corrigir o chute. A causa virou uma checagem por código.

## O que a v3 ainda erra

- **Hora da frente fria (2 respostas):** descreve mal a virada do vento. Em uma delas, diz que a frente entra na segunda noite, mas a previsão já traz SW de 20 nós à meia-noite da primeira. A [análise de erros](../evals/analise-de-erros.md) já apontava esse modo de falha.
- **Comparação sem dado (1 resposta):** chama um lugar de "mais agradável". É uma reprovação discutível.
- **Não consultou (1 resposta):** prometeu verificar a previsão e terminou sem chamar ferramenta.

## Limites

- São 22 respostas de 11 casos. Diferenças de 1 ou 2 respostas, como as de fidelidade, podem ser acaso.
- A v3 foi escrita para corrigir um problema visto nestes mesmos casos. Falta testá-la em casos novos.
- O juiz foi calibrado contra anotações do Claude, sem revisão humana, e é um modelo da mesma família. A nota mostra concordância entre modelos, não acerto comprovado.
- Fidelidade não mede utilidade: resposta que só faz uma pergunta não afirma nenhum dado e conta como fiel.

## Como repetir

```bash
python -m experiments.comparar_prompts \
  --variante v1=prompts/wind-system.v1.md \
  --variante v2=prompts/wind-system.v2.md \
  --variante v3=prompts/wind-system.v3.md \
  --juiz fidelidade_aos_dados=v3@anthropic/claude-sonnet-5-5 -r 2
```

As três rodadas custaram US$ 2,27: US$ 1,18 do Wind e US$ 1,09 do juiz. No Langfuse o total aparece maior, porque cada chamada do juiz ao Claude é registrada duas vezes (`juiz-llm` e `anthropic.messages.create`). Como LLM não é determinístico, os números vão variar.
