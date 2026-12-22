# Wind ⛵ — evals na prática com Langfuse

O Wind é um assistente que sugere ancoragens e dá dicas de vela na costa brasileira. Ele é o pretexto para estudar uma camada completa de evals no Langfuse: tracing, análise de erros, datasets, avaliadores, experimentos, gate de CI e avaliação online.

> **Não é ferramenta de navegação.** Material de estudo. Confira sempre a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho. A base de ancoragens está em **rascunho** e precisa ser revisada contra o Roteiro da DHN antes de qualquer uso.

## Como rodar

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e '.[dev,ui]'
cp .env.example .env   # preencha as chaves do Langfuse e do provedor de LLM
pytest                 # roda sem chaves
```

Publique o prompt v1 no Prompt Management (sem isso o Wind usa o arquivo local e o trace não liga a versão do prompt):

```bash
python scripts/publicar_prompt.py prompts/wind-system.v1.md --label production
```

Converse com ele:

```bash
wind --calado 1.6 --pes 30 --cenario frente_fria_sul   # terminal
streamlit run app/ui.py                                  # web, com 👍/👎
```

Gere tráfego simulado (Etapa 1 pede ~100 conversas):

```bash
python -m simulator.run -n 10                 # comece pequeno e olhe os traces
python -m simulator.run -n 100 --paralelo 6
```

### Post 2: LLM-as-a-judge e calibração

O juiz só vale como métrica depois de concordar com uma referência confiável, de preferência uma pessoa do domínio. Neste estudo a análise de erros e a referência foram anotadas pelo Claude, sem revisão humana. A ordem importa: a anotação vem antes da nota do juiz.

```bash
# 1. conversas novas (as antigas não têm o resultado das tools no trace)
SIM_MODEL=gpt-5.4-mini python -m simulator.run -n 100 --paralelo 4

# 2. análise de erros: exporta, anota evals/analise/anotacoes.md, conta
python -m evals.analise.exportar_traces -n 50
python -m evals.analise.contar

# 3. calibração: escolhe os traces e grava a referência (para anotação humana, use criar_fila)
python -m evals.calibration.selecionar -n 45
python -m evals.calibration.gravar_referencia

# 4. juiz no dev, leitura das discordâncias, novo prompt, de novo; o teste só no fim
python -m evals.calibration.rodar_juiz --juiz fidelidade_aos_dados --versao v1 --conjunto dev
python -m evals.calibration.rodar_juiz --juiz postura_seguranca --versao v1 --conjunto dev
python -m evals.calibration.concordancia

# 5. juiz calibrado dentro do experimento
# (só a fidelidade: a postura não passou na calibração)
python -m experiments.comparar_prompts --juiz fidelidade_aos_dados=v3@anthropic/claude-sonnet-5-5
```

O modelo do juiz vem de `WIND_JUDGE_PROVIDER` e `WIND_JUDGE_MODEL`. Use um diferente do Wind. Detalhes e leitura dos números em [evals/calibration](evals/calibration/README.md). O resultado da comparação dos prompts está em [experiments/resultados-prompts.md](experiments/resultados-prompts.md). O teste em que só o juiz pega a piora está em [experiments/resultados-envolvente.md](experiments/resultados-envolvente.md).

## Como está montado

| Peça | Arquivo | O que faz |
| --- | --- | --- |
| Loop do agente | [app/agent.py](app/agent.py) | Tool calling escrito à mão; um trace `wind-turn` por mensagem, com `session_id`, metadata do barco e tags |
| LLM | [app/llm.py](app/llm.py) | Anthropic ou OpenAI (`WIND_PROVIDER`), cada chamada é uma generation com uso de tokens e prompt ligado |
| Tools | [app/tools.py](app/tools.py) | `buscar_ancoragens`, `previsao_marinha`, `consultar_mare`, `buscar_dicas` (retriever) |
| RAG | [app/rag.py](app/rag.py) | BM25 em Python puro sobre [data/notas](data/notas) |
| Prompt v1 | [prompts/wind-system.v1.md](prompts/wind-system.v1.md) | Variáveis `{{data_hoje}}` e `{{barco}}` |
| Base | [data/ancoragens.json](data/ancoragens.json) | 17 ancoragens em 3 regiões, todas `rascunho` |
| Fixtures | [data/fixtures](data/fixtures) | 5 cenários de previsão e 5 tábuas de maré **sintéticos** |
| Simulador | [simulator/](simulator) | 10 personas, conversa com o Wind e manda o score `satisfacao` |
| Evaluators de código | [evals/evaluators](evals/evaluators) | `restricoes`, `consultou_tools` e `direcao_da_busca` |
| Juízes | [evals/judges](evals/judges) | `fidelidade_aos_dados` e `postura_seguranca`, com prompts em [prompts/judges](prompts/judges) |
| Análise de erros | [evals/analise](evals/analise) | Exporta traces para anotar e conta as categorias |
| Calibração | [evals/calibration](evals/calibration) | Juiz contra referência: kappa, matriz de confusão, custo e latência |

### Previsão gravada x ao vivo

`WIND_FORECAST_MODE=fixture` (padrão) usa os cenários em `data/fixtures/previsoes`; "hoje" passa a ser a data base do cenário. Cada persona e cada item de dataset escolhe seu cenário. `live` consulta a Open-Meteo e só deve rodar com o simulador, nunca em experimento ou CI.

Para trocar dados sintéticos por reais:

```bash
python scripts/gravar_previsao.py --nome frente_real_2027_02   # grava Open-Meteo como fixture
python scripts/gerar_fixtures_sinteticas.py                    # regenera os sintéticos
```

## Roteiro

- [x] Etapa 1 (código): app, tools, RAG, instrumentação, prompt v1, simulador
- [ ] Etapa 1 (dados): revisar a base, chegar a ~40 ancoragens, gerar ~100 conversas, análise de erros → [evals/analise-de-erros.md](evals/analise-de-erros.md)
- [x] Etapa 2 (código): evaluators de código, `run_experiment`, juízes de fidelidade e de postura, scripts de calibração
- [ ] Etapa 2 (dados): anotar os traces, calibrar os juízes no dev e medir no teste → `evals/calibration/resultados.md`
- [ ] Etapa 2: dataset `wind-golden`
- [ ] Etapa 3: gate de CI, avaliação online, loop produção → dataset

Uma tag git por post: `post-1`, `post-2`, `post-3`.
