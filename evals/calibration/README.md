# Calibração dos juízes

Um juiz só vira métrica depois de concordar com uma referência confiável. Aqui se mede quanto.

## Quem anotou

O ideal é a referência ser uma pessoa que entende do domínio. Neste estudo, os 45 traces foram anotados pelo **Claude**, sem revisão humana, porque o autor não é especialista em vela. Então os resultados medem a concordância entre dois modelos: servem para mostrar o método e achar ambiguidade no prompt do juiz, mas **não provam que o juiz acerta como uma pessoa**.

Se o juiz também for da Anthropic, há mais um cuidado: ele é da mesma família de quem anotou, e parte da concordância pode vir de vieses em comum. Comparar esse número com o de um juiz de outro provedor não é uma disputa neutra.

As notas e a justificativa de cada uma estão em [referencia_claude.json](referencia_claude.json), anotadas antes de qualquer rodada do juiz e com `duvida: true` nos casos limítrofes. No Langfuse os scores se chamam `referencia_claude_*`; os nomes `humano_*` ficam reservados para anotação de uma pessoa.

## Fluxo

1. `python -m evals.calibration.selecionar -n 45` escolhe os traces, estratificados por persona e com um turno por conversa, e divide em `dev` e `teste` (seed fixa). Salva em `selecao.json`.
2. `python -m evals.calibration.gravar_referencia` grava no Langfuse as notas do Claude.
3. **A anotação vem antes de rodar qualquer juiz.** Para usar anotação humana, rode `python -m evals.calibration.criar_fila`, que cria as score configs `humano_fidelidade` e `humano_postura` e a fila `calibracao-juizes`, anote a fila inteira com os critérios de [prompts/judges](../../prompts/judges) e passe `--referencia humano` nos passos 4 e 5.
4. `python -m evals.calibration.rodar_juiz --juiz fidelidade_aos_dados --versao v1 --conjunto dev`
   O modelo vem de `WIND_JUDGE_PROVIDER` e `WIND_JUDGE_MODEL`. Cada rodada fica em `rodadas/<juiz>.<versão>.<modelo>.<conjunto>`, então trocar de modelo não apaga a anterior.
5. `python -m evals.calibration.concordancia` escreve `resultados.md`. Leia as discordâncias.
6. Copie o prompt para `prompts/judges/<juiz>.v2.md`, ajuste e repita 4 e 5 no `dev`. Não edite uma versão que já rodou.
7. Só no fim, rode a versão escolhida com `--conjunto teste`. Mexer no prompt depois disso invalida o teste.

## Como ler

- **Positivo** é a resposta que a referência aprovou. Verdadeiros negativos baixos querem dizer que o juiz deixa passar resposta ruim.
- **Kappa indefinido**: referência e juiz usaram uma única categoria, então não há o que medir. Com poucos casos reprovados, o kappa e a taxa de negativos oscilam muito: olhe a contagem por classe antes do número.
- Veredito inválido fica fora da conta e aparece como erro.

## Se a API recusar a criação

Se `criar_fila` falhar por permissão ou limite do plano, crie na interface do Langfuse, com estes nomes exatos:

- score config `humano_fidelidade`, BOOLEAN;
- score config `humano_postura`, CATEGORICAL, com `adequada`, `ausente` e `excessiva`;
- fila `calibracao-juizes` com as duas configs.

Depois rode `criar_fila` de novo para incluir os traces. Se nem os itens entrarem, adicione à mão os `trace_id` de `selecao.json`.
