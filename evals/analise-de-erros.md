# Análise de erros — Etapa 1

Método de open coding e axial coding (Hamel Husain e Shreya Shankar). Nada de métrica antes de terminar esta página.

## 1. Gerar e exportar

1. `python -m simulator.run -n 100` e confira no Langfuse que cada conversa virou uma sessão.
2. `python -m evals.analise.exportar_traces -n 50` gera `evals/analise/anotacoes.md`, misturando personas.

## 2. Open coding

Para cada trace, leia a conversa e o resultado das tools e preencha `primeiro_erro` com **só o primeiro erro**, em texto livre, com o olhar de quem veleja. Se não houver erro, escreva `ok`.

## 3. Axial coding

Releia as anotações, agrupe em categorias e preencha `categoria`. Depois rode `python -m evals.analise.contar`, que reescreve só o trecho abaixo. A coluna Definição é sua e fica preservada.

<!-- contagem:inicio -->
_(aguardando anotação)_
<!-- contagem:fim -->

O "pronto" da Etapa 1 são os cinco modos de falha mais frequentes, com frequência. Cada um vira candidato a evaluator na Etapa 2, e a matriz do plano é revista a partir daqui.
