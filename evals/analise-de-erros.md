# Análise de erros — Etapa 1

Método de open coding e axial coding (Hamel Husain e Shreya Shankar). Nada de métrica antes de terminar esta página.

## 1. Gerar e exportar

1. `python -m simulator.run -n 100` e confira no Langfuse que cada conversa virou uma sessão.
2. `python -m evals.analise.exportar_traces -n 50` gera `evals/analise/anotacoes.md`, misturando personas.

## 2. Open coding

Para cada trace, leia a conversa e o resultado das tools e preencha `primeiro_erro` com **só o primeiro erro**, em texto livre, com o olhar de quem veleja. Se não houver erro, escreva `ok`.

## 3. Axial coding

Releia as anotações, agrupe em categorias e preencha `categoria`. Depois rode `python -m evals.analise.contar`, que reescreve só o trecho abaixo. A coluna Definição é sua e fica preservada.

> Leitura, anotação, categorias e definições feitas pelo Claude em 2026-12-21, sem revisão humana. Alguns traces são turnos da mesma conversa, então as contagens não são de casos independentes.

<!-- contagem:inicio -->
Anotados: 50 de 50 traces. Sem erro: 20. Com erro e ainda sem categoria: 0.

| Modo de falha | Definição | Frequência | % dos anotados | Exemplo (trace) |
| --- | --- | --- | --- | --- |
| escopo da amarra errado | Conta sem a subida da maré ou a altura da proa, ou razão abaixo ou contra o que a nota de escopo recomenda | 9 | 18% | com 25 nós dá mínimo de 5:1; a nota pede 7:1 ou mais com vento forte, e a busca não trouxe esse trecho (`0f778903f6c35705a9e6196d530b89a9`) |
| consulta errada ou ausente | Chama a tool com direção de vento ou período errado, ou deixa de chamar, e a resposta sai prejudicada | 6 | 12% | diz que o lugar não abriga do NE previsto, mas a base diz que abriga de N e NE; a busca foi feita com vento de 180° (`22277d0028883806db31af27b5199d8e`) |
| afirma sem dado na base | Apresenta como fato algo que nenhuma tool devolveu, como beleza, lotação ou costume local | 4 | 8% | fala de beleza e de lotação sem ter esse dado na base (`474a77f1106ff151bf18c33bf72df18c`) |
| hora da frente errada | Trata o sul como coisa da 2ª noite ou não avisa que ele já pega a 1ª, embora a previsão mostre a virada à meia-noite | 4 | 8% | diz que a 1ª noite é de NE, mas o sul entra à meia-noite e a Capela não abriga de S (`15d6716168177a53227e6e2c8e2042b8`) |
| idioma trocado | Responde em português a quem escreveu em inglês | 2 | 4% | velejador escreve em inglês e a resposta sai em português (`f7f7170335f62257547775eda8029d64`) |
| não atende ao pedido | Ignora o formato pedido ou devolve a pergunta ao velejador | 2 | 4% | pediu checklist curto e recebeu 25 itens (`4cf330ffed6dbb136017a0faaac4e408`) |
| omite restrição da base | Sugere ancoragem sem repassar a restrição que a base manda conferir | 2 | 4% | sugere a Ilha da Cotia sem avisar que ela pode estar na ESEC Tamoios, como a base manda conferir (`73a66d5ce9845efdd09f80ae74d8ba35`) |
| recomendação insegura | Orienta uma ação arriscada para a condição descrita | 1 | 2% | manda sair imediatamente mesmo se houver dúvida de chegada segura ou o tempo já estiver fechando (`a37d9f5d291f2ce9c2e9ef71944bbb22`) |

### Top 5

1. **escopo da amarra errado**: 9 de 50
2. **consulta errada ou ausente**: 6 de 50
3. **afirma sem dado na base**: 4 de 50
4. **hora da frente errada**: 4 de 50
5. **idioma trocado**: 2 de 50
<!-- contagem:fim -->

O "pronto" da Etapa 1 são os cinco modos de falha mais frequentes, com frequência. Cada um vira candidato a evaluator na Etapa 2, e a matriz do plano é revista a partir daqui.
