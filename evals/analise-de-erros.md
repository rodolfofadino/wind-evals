# Análise de erros — Etapa 1

Método de open coding e axial coding (Hamel Husain e Shreya Shankar). Nada de métrica antes de terminar esta página.

## 1. Gerar e ler

1. `python -m simulator.run -n 100` e confira no Langfuse que cada conversa virou uma sessão.
2. Crie uma annotation queue `etapa-1-open-coding` e coloque 50 traces nela (filtre por tag `simulador`, misture personas).
3. Crie a score config `primeiro_erro` (TEXT) para anotar.

## 2. Open coding

Para cada trace, leia a conversa e os spans de tool e anote **só o primeiro erro**, em texto livre, com o olhar de quem veleja. Se não houver erro, anote `ok`.

| # | session_id | persona | primeiro erro (texto livre) |
| --- | --- | --- | --- |
| 1 | | | |

## 3. Axial coding

Agrupe as anotações em categorias e conte.

| Modo de falha | Definição | Exemplo (session_id) | Frequência |
| --- | --- | --- | --- |
| | | | |

## 4. Top 5

O "pronto" da Etapa 1: os cinco modos de falha mais frequentes, com frequência. Cada um vira candidato a evaluator na Etapa 2, e a matriz do plano é revista a partir daqui.
