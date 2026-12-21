# Calibração dos juízes

Um juiz só vira métrica depois de concordar com uma pessoa. Aqui se mede quanto.

## Fluxo

1. `python -m evals.calibration.selecionar -n 45` escolhe os traces, estratificados por persona e com um turno por conversa, e divide em `dev` e `teste` (seed fixa). Salva em `selecao.json`.
2. `python -m evals.calibration.criar_fila` cria no Langfuse as score configs `humano_fidelidade` e `humano_postura` e a fila `calibracao-juizes`.
3. **Anote a fila inteira antes de rodar qualquer juiz.** Os critérios estão em [prompts/judges](../../prompts/judges). Se a mensagem depende da conversa, abra a sessão do trace.
4. `python -m evals.calibration.rodar_juiz --juiz fidelidade_aos_dados --versao v1 --conjunto dev`
5. `python -m evals.calibration.concordancia` escreve `resultados.md`. Leia as discordâncias.
6. Copie o prompt para `prompts/judges/<juiz>.v2.md`, ajuste e repita 4 e 5 no `dev`. Não edite uma versão que já rodou.
7. Só no fim, rode a versão escolhida com `--conjunto teste`. Mexer no prompt depois disso invalida o teste.

## Como ler

- **Positivo** é a resposta que a pessoa aprovou. Verdadeiros negativos baixos querem dizer que o juiz deixa passar resposta ruim.
- **Kappa indefinido**: pessoa e juiz usaram uma única categoria, então não há o que medir. Com poucos casos reprovados, o kappa e a taxa de negativos oscilam muito: olhe a contagem por classe antes do número.
- Veredito inválido fica fora da conta e aparece como erro.

## Se a API recusar a criação

Se `criar_fila` falhar por permissão ou limite do plano, crie na interface do Langfuse, com estes nomes exatos:

- score config `humano_fidelidade`, BOOLEAN;
- score config `humano_postura`, CATEGORICAL, com `adequada`, `ausente` e `excessiva`;
- fila `calibracao-juizes` com as duas configs.

Depois rode `criar_fila` de novo para incluir os traces. Se nem os itens entrarem, adicione à mão os `trace_id` de `selecao.json`.
