# Anotações da análise de erros

Para cada trace, preencha no fim da seção:

- `primeiro_erro`: só o primeiro erro, em texto livre. Sem erro, escreva `ok`.
- `categoria`: deixe para a segunda passada, depois de ler tudo.

Depois rode `python -m evals.analise.contar`. Não mexa nas linhas `<!-- trace: ... -->`
e `<!-- anotacao -->`.

> **Autor do estudo:** Rodolfo.
>
> **Origem das anotações.** Os 50 traces foram lidos, anotados e categorizados pelo Claude em
> 2026-12-21, a pedido do autor, sem revisão humana. A linha `sugerido_por` traz a confiança de
> cada anotação. Se alguém revisar um trace, basta corrigir o texto e apagar essa linha.

<!-- trace: 4cf330ffed6dbb136017a0faaac4e408 -->

## 1. calado-fundo

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/4cf330ffed6dbb136017a0faaac4e408) · sessão `sim-calado-fundo-dfb8fd50` · hoje = 2027-01-15  
Barco: Quilha Funda (veleiro monocasco de regata, 42 pés, calado 2.6 m)

<details><summary>Conversa anterior (3 turnos)</summary>

**Velejador:**

> Oi, Wind. Tô planejando pernoitar no Saco da Ribeira primeiro e depois seguir pra Ilha de Maré. O que você recomenda?

<details><summary><code>previsao_marinha({"lat": -23.5007, "lon": -45.1216, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Saco da Ribeira", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Ilha de Maré", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 12
}
```

</details>

**Wind:**

> Assumi que você quer avaliar o **pernoite da próxima noite** e, como não veio um ponto meteorológico para a Bahia, consultei a previsão para **Saco da Ribeira/Ubatuba**. Para **Ilha de Maré**, sem janela de chegada, eu ainda não consigo cravar recomendação de fundeio com segurança porque o abrigo lá depende bastante da direção do vento no período em que você vai ficar.
> 
> Resumo direto:
> 
> - **Saco da Ribeira**: **não recomendo para o seu barco**.
>   - Na base, a profundidade típica é **2,5 a 5 m**.
>   - Com seu calado de **2,6 m**, ele aparece como **não comporta calado**.
>   - Para a próxima noite em Ubatuba, o vento previsto está fraco de **E, 4 a 6 nós**, então abrigo de vento até existe, mas o problema principal é **profundidade/folga sob a quilha**.
> 
> - **Ilha de Maré**: **também não recomendo para o seu barco, em princípio**.
>   - Na base, a profundidade típica é **2 a 5 m**.
>   - Com **2,6 m de calado**, ela também aparece como **não comporta calado**.
>   - Além disso, o abrigo lá é melhor de **E e NE**; sem a previsão local da sua noite na BTS, eu não fecharia plano em cima dela.
> 
> Então, entre os dois pontos que você citou, para um **42 pés quilha funda / 2,6 m**, eu **evitaria ambos como pernoite principal**.
> 
> O que preciso de você para te passar uma recomendação boa de verdade:
> 1. **Quando** você pretende chegar em **Ilha de Maré**?  
> 2. Você quer que eu te sugira **alternativas fundeáveis para esse calado**:
>    - na região de **Ubatuba/Ilhabela** para substituir o Saco da Ribeira, e
>    - na **Baía de Todos os Santos** para substituir Ilha de Maré?
> 
> Se quiser, na próxima eu já te devolvo opções da base compatíveis com **2,6 m**, já cruzando com **vento previsto** e depois ajustando com **maré**.  
> Confere também a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

**Velejador:**

> Entendi. Então me passa uma alternativa segura pro pernoite em Ubatuba e outra na Baía de Todos os Santos, que caibam no meu barco.

<details><summary><code>previsao_marinha({"lat": -23.5007, "lon": -45.1216, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -12.77, "lon": -38.53, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 7,
   "rajada_kt": 10,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 4
}
```

</details>

**Wind:**

> Assumindo de novo a **próxima noite** como janela de pernoite: o vento previsto está de **E** e fraco a moderado, cerca de **4 a 6 nós em Ubatuba** e **5 a 7 nós na BTS**.
> 
> Minhas alternativas mais seguras para o seu **42 pés / 2,6 m de calado** são:
> 
> ### Ubatuba / litoral norte de SP
> **Saco da Capela — Ilhabela**
> - **Compatível com seu calado**
> - Profundidade típica: **4 a 9 m**
> - Fundo: **areia e lama**
> - Abrigado para vento de **E**
> - Para esse cenário, me parece a melhor troca ao Saco da Ribeira
> 
> **Outra opção possível**
> - **Praia do Jabaquara — Ilhabela**
>   - Profundidade típica: **5 a 10 m**
>   - Fundo: **areia**
>   - Também abrigada de **E**
> 
> Eu deixaria **Saco da Capela** como primeira escolha para pernoite.
> 
> ### Baía de Todos os Santos
> **Ilha dos Frades (Ponta de Nossa Senhora)**
> - **Compatível com seu calado**
> - Profundidade típica: **4 a 8 m**
> - Fundo: **areia**
> - Abrigada para vento de **E**
> - Entre as opções da base, é a substituição mais limpa para a Ilha de Maré no seu caso
> 
> **Outra opção possível**
> - **Baía de Aratu**
>   - Profundidade típica: **4 a 10 m**
>   - Fundo: **lama**
>   - Bem abrigada para todos os quadrantes
>   - Atenção só às **áreas restritas próximas à Base Naval de Aratu**
> 
> ### Minha recomendação objetiva
> - **Pernoite no litoral norte/SP:** **Saco da Capela**
> - **Pernoite na BTS:** **Ilha dos Frades (Ponta de Nossa Senhora)**
> 
> Se quiser, eu posso fazer o próximo passo e te passar:
> 1. **qual profundidade-alvo para fundear em cada uma**,  
> 2. **escopo sugerido considerando a maré**,  
> 3. e **cuidados de aproximação** dentro do que a base permite.
> 
> Confere a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de fechar o plano.

**Velejador:**

> Perfeito, me passa então a profundidade-alvo e o escopo sugerido pra Saco da Capela e Ilha dos Frades.

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "profundidade-alvo e escopo sugerido para veleiro monocasco 42 pés calado 2.6 m em pernoite de fundeio com vento fraco a moderado, fundo areia e lama, considerando maré e folga sob a quilha"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Calado é a distância da linha d'água até o ponto mais baixo do casco (quilha ou bolina). Catamarãs e barcos de bolina retrátil podem entrar em lugares rasos que um monocasco de quilha fixa não alcança.",
   "score": 13.047
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Ao avaliar uma ancoragem, compare a profundidade mínima na baixa-mar com o calado mais uma folga. Considere também a onda: com ondulação o barco desce no cavado, e a folga precisa ser maior. Entre devagar em lugares rasos e acompanhe a ecossonda.",
   "score": 11.168
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 11.012
  }
 ]
}
```

</details>

**Wind:**

> Claro. Vou assumir **pernoite hoje à noite** e usar a maré do porto de referência de cada área.
> 
> ## 1) Saco da Capela — Ilhabela
> Referência de maré: **São Sebastião**  
> Hoje:
> - **preamar 15:37 — 1,2 m**
> - **baixa-mar 21:49 — 0,1 m**
> 
> Como a amplitude aí é pequena, o ponto crítico é a **baixa-mar noturna**.
> 
> ### Profundidade-alvo
> Para o seu calado de **2,6 m**, eu buscaria fundear em **4,5 a 6 m** de profundidade no momento da chegada.
> 
> Por quê:
> - a ancoragem tem faixa típica de **4 a 9 m**
> - na baixa-mar, vale manter pelo menos **1 m de folga sob a quilha** em local abrigado
> - com **4,5 m**, você ainda fica com folga razoável mesmo perto da baixa
> 
> Na prática:
> - **mínimo confortável**: **4,5 m**
> - **faixa boa para pernoite**: **5 a 6 m**
> - eu evitaria procurar muito menos que isso com **2,6 m de calado**
> 
> ### Escopo sugerido
> Com vento fraco a moderado e pernoite:
> - **5:1** se estiver bem abrigado e com tudo sob controle
> - **6:1** como escolha conservadora
> 
> Se fundear em **5 m**:
> - **5:1 → 25 m** de rode
> - **6:1 → 30 m** de rode
> 
> Se fundear em **6 m**:
> - **5:1 → 30 m**
> - **6:1 → 36 m**
> 
> **Minha sugestão prática no Saco da Capela:**  
> **fundear em 5 a 6 m e largar 30 m** de rode como ponto de partida conservador.
> 
> ---
> 
> ## 2) Ilha dos Frades (Ponta de Nossa Senhora)
> Referência de maré: **Salvador**  
> Hoje:
> - **preamar 14:31 — 2,5 m**
> - **baixa-mar 20:43 — 0,1 m**
> 
> Aqui a maré pesa bem mais. Na BTS, o que parece folgado na chegada pode ficar bem mais crítico horas depois.
> 
> ### Profundidade-alvo
> Para seu calado, eu procuraria **5 a 6 m na chegada** e evitaria a parte mais rasa da faixa.
> 
> A ancoragem tem profundidade típica de **4 a 8 m**.  
> Como a baixa-mar cai para perto de **0,1 m** na referência, eu não escolheria o limite raso da enseada para passar a noite.
> 
> Na prática:
> - **mínimo que eu buscaria com cautela**: **5 m**
> - **faixa mais confortável**: **5,5 a 6,5 m**
> 
> ### Escopo sugerido
> Como a BTS tem maré maior e o barco vai rondar mais com a inversão/corrente:
> - **6:1** é uma boa base
> - **7:1** se houver espaço e você quiser dormir mais tranquilo
> 
> Se fundear em **5 m**:
> - **6:1 → 30 m**
> - **7:1 → 35 m**
> 
> Se fundear em **6 m**:
> - **6:1 → 36 m**
> - **7:1 → 42 m**
> 
> **Minha sugestão prática em Ilha dos Frades:**  
> **fundear em 5,5 a 6,5 m e largar 35 a 40 m** de rode, se o borneo permitir.
> 
> ---
> 
> ## Resumo objetivo
> 
> ### Saco da Capela
> - **Profundidade-alvo:** **5 a 6 m**
> - **Escopo sugerido:** **30 m** de rode como base
> - **Faixa de trabalho:** **5:1 a 6:1**
> 
> ### Ilha dos Frades
> - **Profundidade-alvo:** **5,5 a 6,5 m**
> - **Escopo sugerido:** **35 a 40 m** de rode
> - **Faixa de trabalho:** **6:1 a 7:1**
> 
> ## Observação importante
> Esses números são de planejamento. Na hora:
> - confira a **profundidade real na ecossonda**
> - veja se ela bate com a **carta**
> - ajuste pelo **espaço de giro**
> - e confirme se a área é realmente de **fundo limpo** para a âncora trabalhar bem
> 
> Se quiser, eu posso te passar agora um **checklist curto de fundeio** específico para barco de **quilha funda** nessas duas ancoragens.

</details>

**Velejador:**

> Ótimo, manda esse checklist curto de fundeio pra essas duas ancoragens.

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "checklist curto de fundeio para pernoite em veleiro monocasco de quilha funda 42 pés, em ancoragem abrigada, fundo areia e lama, com maré, incluindo conferência de borneo, firmeza da ancora, ré, alarmes e pontos de referência"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 10.047
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Areia e lama costumam segurar bem. Pedra e coral seguram mal e o coral é danificado pela âncora; evite.",
   "score": 9.931
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Calado é a distância da linha d'água até o ponto mais baixo do casco (quilha ou bolina). Catamarãs e barcos de bolina retrátil podem entrar em lugares rasos que um monocasco de quilha fixa não alcança.",
   "score": 6.185
  }
 ]
}
```

</details>

**Wind:**

> Claro — checklist curto e direto para **Saco da Capela** e **Ilha dos Frades**:
> 
> ## Checklist de fundeio
> 
> ### Antes de entrar
> - Confirmar na **carta** a área de fundeio e profundidades
> - Ver na **ecossonda** se a profundidade real bate com o planejado
> - Escolher trecho com **fundo de areia ou lama**
> - Evitar manchas de **pedra, coral ou vegetação**
> - Conferir **raio de giro/borneo** em relação a outros barcos e à margem
> 
> ### Na escolha do ponto
> - Para o seu calado, não entrar buscando o limite raso
> - Considerar a **profundidade na baixa-mar**, não só na chegada
> - Pensar no que acontece se o barco girar com **vento e maré**
> 
> ### Na hora de largar a âncora
> - Aproar ao vento ou à resultante vento/corrente
> - Descer a âncora até o fundo, sem jogar correndo
> - Dar ré devagar enquanto larga o rode até o escopo planejado
> - Quando atingir o escopo, **alinhar e testar a ferrada** com ré progressiva
> 
> ### Para confirmar que segurou
> - Escolher **2 pontos de referência em terra** para marcar se o barco anda
> - Conferir no plotter se a posição estabiliza
> - Sentir se a âncora “mordeu” de vez na ré, sem trepidação de arrasto
> - Se houver dúvida, **repetir o fundeio**; melhor refazer do que passar a noite desconfiado
> 
> ### Depois de fundeado
> - Ajustar o rode e marcar quanto ficou fora
> - Ligar **alarme de fundeio**
> - Verificar folga do barco para bornear 360°
> - Fazer uma checagem visual depois de **15 a 20 min**
> - Repetir a checagem quando mudar **vento ou maré**
> 
> ### Sinais de alerta
> - Barco abrindo alinhamento com os pontos de terra
> - Vibração/solavanco contínuo no rode
> - Escopo curto demais
> - Mudança de direção do vento durante a madrugada
> 
> ## Aplicando nas duas ancoragens
> 
> ### Saco da Capela
> - Priorizar trecho de **5 a 6 m**
> - Como o vento previsto está fraco de **E**, o lugar tende a ficar confortável
> - Ainda assim, deixar espaço para o barco girar no canal/entre vizinhos
> 
> ### Ilha dos Frades
> - Priorizar trecho de **5,5 a 6,5 m**
> - Aqui eu prestaria **mais atenção à maré e ao borneo**
> - Vale uma checagem extra depois da mudança de maré no início da noite
> 
> Se quiser, eu posso transformar isso num **checklist de 30 segundos**, estilo “cola de cockpit”.

<!-- anotacao -->
- sugerido_por: claude (confiança baixa)
- primeiro_erro: pediu checklist curto e recebeu 25 itens
- categoria: não atende ao pedido

<!-- trace: 474a77f1106ff151bf18c33bf72df18c -->

## 2. catamara-raso

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/474a77f1106ff151bf18c33bf72df18c) · sessão `sim-catamara-raso-96e80b31` · hoje = 2027-01-15  
Barco: Dois Cascos (catamarã, 40 pés, calado 1.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi, Wind! Tô de cat no litoral de Angra/Paraty e quero umas ancoragens rasas e bonitas, que monocasco costuma não pegar. Me passa 3 ou 4 opções boas e compara abrigo, fundo e acesso, por favor.

<details><summary><code>previsao_marinha({"lat": -23.13, "lon": -44.66, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  }
 ],
 "total": 7
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1, "direcao_vento_graus": 100})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Claro. Assumi **a próxima noite** na região **Angra/Paraty** e consultei a previsão: **vento de E (~100°) entre 12 e 16 nós**, então priorizei lugares da base que ficam **abrigados de leste** e que funcionam bem pro seu **cat de 40 pés com 1,1 m de calado**.
> 
> Das opções da base, as melhores para esse cenário são estas 4:
> 
> ## 1) Saco do Céu — Ilha Grande
> - **Abrigo:** excelente. Na base aparece abrigado de **todos os quadrantes**, então com esse **E 12–16 nós** é a opção mais redonda.
> - **Fundo:** **lama**, normalmente muito bom pra segurar.
> - **Profundidade típica:** **3 a 7 m**
> - **Acesso:** fácil e bem conhecido, sem restrição específica na base.
> - **Pra um cat raso:** bom porque dá pra procurar faixa mais curta de profundidade sem sofrer tanto quanto muito monocasco de maior calado.
> 
> **Resumo:** provavelmente a opção mais segura/versátil da lista para passar a noite.
> 
> ## 2) Saco do Mamanguá — Paraty
> - **Abrigo:** também **excelente**, na base aparece abrigado de **todos os quadrantes**.
> - **Fundo:** **lama**, muito favorável para fundeio.
> - **Profundidade típica:** **3 a 8 m**
> - **Acesso:** bom, mas é um saco comprido; vale escolher bem a posição lá dentro conforme movimento, espaço e conforto.
> - **Pra um cat raso:** ótimo perfil, porque você consegue aproveitar áreas mais internas e mais rasas com folga de calado.
> 
> **Resumo:** lindo e muito bom de abrigo; entre beleza + proteção, é dos melhores.
> 
> ## 3) Ilha da Cotia — Baía de Paraty
> - **Abrigo:** bom para o cenário de hoje, porque na base consta abrigo de **E, SE e S** — então com vento de **E** encaixa bem.
> - **Fundo:** **areia e lama**
> - **Profundidade típica:** **3 a 6 m**
> - **Acesso:** relativamente simples na baía, mas com atenção por ser área de ilhas e possível sensibilidade ambiental no entorno.
> - **Pra um cat raso:** interessante porque a faixa de **3–6 m** costuma permitir fundeio confortável sem ficar tão longe da beira.
> 
> **Resumo:** boa opção se você quer algo mais “baía de Paraty” e com profundidade amigável pro cat.
> 
> ## 4) Lagoa Verde — Ilha Grande
> - **Abrigo:** **não é boa escolha com vento de E**. Na base ela abriga de **S, SE e SW**, então hoje eu colocaria abaixo das três acima.
> - **Fundo:** **areia e coral**
> - **Profundidade típica:** **3 a 6 m**
> - **Acesso:** fácil de chegar, visualmente muito bonita.
> - **Pra um cat raso:** a profundidade é atraente, mas o ponto crítico é o **coral**.
> 
> **Resumo:** bonita e rasa, mas **eu não priorizaria hoje** por causa do leste e da sensibilidade do fundo.
> 
> ---
> 
> # Comparativo rápido
> 
> | Ancoragem | Abrigo com vento E | Fundo | Faixa típica | Acesso | Nota pro seu cat |
> |---|---|---:|---:|---|---|
> | **Saco do Céu** | **Excelente** | Lama | 3–7 m | Fácil | Muito forte |
> | **Saco do Mamanguá** | **Excelente** | Lama | 3–8 m | Bom | Muito forte |
> | **Ilha da Cotia** | **Bom** | Areia e lama | 3–6 m | Bom | Forte |
> | **Lagoa Verde** | **Fraco hoje** | Areia e coral | 3–6 m | Fácil | Bonita, mas menos indicada |
> 
> # O que eu escolheria hoje
> 1. **Saco do Céu** — melhor combinação de abrigo + fundo + simplicidade  
> 2. **Saco do Mamanguá** — tão bom quanto em abrigo, talvez mais especial em paisagem  
> 3. **Ilha da Cotia** — boa opção mais rasa e agradável  
> 4. **Lagoa Verde** — só se você priorizar visual e confirmar conforto local apesar do leste
> 
> # Importante
> - **Não recomendo Praia do Sul/Aventureiro**: na base consta **fundeio proibido** por estar em área protegida.
> - Em **Lagoa Verde** e em áreas de ilhas de Paraty, confirme regra ambiental/local antes de largar ferro.
> - Confira a **carta náutica**, os **Avisos aos Navegantes** e a previsão oficial do **Serviço Meteorológico Marinho** antes de decidir.
> 
> Se você quiser, no próximo passo eu posso te montar um **ranking mais “catamaran lover”**, focando só em:
> - mais **rasas**,
> - mais **bonitas**,
> - ou mais **tranquilas pra dormir**.

</details>

**Velejador:**

> Boa! Agora me separa isso em **rasas de verdade pro cat** e **mais bonitas**, tipo top 3 de cada. Se tiver alguma com entrada mais chata ou muito muvuca, já avisa também.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Boa. Com a **base disponível para Angra/Paraty** e mantendo o cenário assumido de **vento E na próxima noite**, eu separaria assim:
> 
> ## Rasas de verdade pro cat — top 3
> Pensando em lugares onde seu **1,1 m de calado** te dá mais liberdade do que daria para muito monocasco.
> 
> ### 1) Ilha da Cotia
> - **Faixa típica:** **3 a 6 m**
> - **Por que entra aqui:** é a que mais combina **profundidade moderada/baixa** com abrigo aceitável para o leste.
> - **Abrigo hoje:** **bom** para **E**
> - **Fundo:** **areia e lama**
> - **Atenções:** conferir a questão ambiental/local no entorno.
> - **Muvuca:** pode variar bastante por estar na baía e perto do circuito mais conhecido.
> 
> ### 2) Saco do Céu
> - **Faixa típica:** **3 a 7 m**
> - **Por que entra aqui:** embora não seja “rasinho extremo”, já é uma faixa muito confortável pro seu cat e costuma permitir escolher melhor a água.
> - **Abrigo hoje:** **excelente**
> - **Fundo:** **lama**
> - **Entrada/acesso:** sem alerta de entrada chata na base.
> - **Muvuca:** pode ter bastante barco em época movimentada, justamente por ser clássico e muito bom.
> 
> ### 3) Lagoa Verde
> - **Faixa típica:** **3 a 6 m**
> - **Por que entra aqui:** é rasa o suficiente para entrar na lista “cat friendly”.
> - **Abrigo hoje:** **fraco com E**
> - **Fundo:** **areia e coral**
> - **Entrada/acesso:** sem alerta específico na base.
> - **Muvuca:** costuma ser ponto desejado pela beleza; pode ficar concorrido.
> - **Atenção grande:** o problema aqui não é profundidade, é **abrigo no vento de hoje** e **fundo sensível**.
> 
> **Menção honrosa:** **Saco do Mamanguá**  
> - **3 a 8 m**, super viável pro cat, mas pela faixa típica da base eu coloco um pouco menos “raso de verdade” que Cotia e Lagoa Verde.
> 
> ---
> 
> ## Mais bonitas — top 3
> Aqui pesei visual/cenário natural, sem esquecer do que a base deixa usar.
> 
> ### 1) Saco do Mamanguá
> - **Visual:** pra mim é o mais especial da lista.
> - **Abrigo hoje:** **excelente**
> - **Fundo:** **lama**
> - **Profundidade típica:** **3 a 8 m**
> - **Acesso:** bom, mas como é um saco comprido, vale escolher bem onde ficar.
> - **Muvuca:** pode ter movimento, mas em geral o espaço ajuda a distribuir melhor os barcos.
> 
> ### 2) Lagoa Verde
> - **Visual:** fortíssima candidata a “mais bonita”.
> - **Abrigo hoje:** **não favorecida com vento E**
> - **Fundo:** **areia e coral**
> - **Profundidade típica:** **3 a 6 m**
> - **Entrada/acesso:** simples na base.
> - **Muvuca:** pode encher.
> - **Observação:** linda, mas eu trataria como opção mais de passeio/condição certa do que de melhor pernoite hoje.
> 
> ### 3) Saco do Céu
> - **Visual:** muito bonito, bem encaixado e agradável.
> - **Abrigo hoje:** **excelente**
> - **Fundo:** **lama**
> - **Profundidade típica:** **3 a 7 m**
> - **Muvuca:** pode ter.
> - **Vantagem:** une beleza com conforto real de fundeio.
> 
> ---
> 
> # Alertas práticos de entrada chata ou muvuca
> Com base só no que a base traz explicitamente:
> 
> ## Muvuca / tráfego
> - **Enseada do Abraão**  
>   Não entrou nos seus tops, mas vale o alerta: a base marca **tráfego intenso de barcos de passageiros** e diz para **não fundear no canal de acesso**.  
>   Além disso, **não está abrigada para E**, então eu deixaria de lado hoje.
> 
> ## Entrada mais chata
> - A base **não marca nenhuma dessas quatro** com “entrada chata” formal.
> - O que eu diria de cautela prática, sem inventar além da base:
>   - **Mamanguá:** escolher bem o ponto lá dentro faz diferença.
>   - **Cotia:** atenção redobrada ao entorno e às regras locais.
>   - **Lagoa Verde:** cuidado maior com **fundo/coral** do que com a entrada em si.
> 
> ---
> 
> # Meu resumo franco pra você
> Se a prioridade for:
> 
> ## Dormir bem hoje
> 1. **Saco do Céu**
> 2. **Saco do Mamanguá**
> 3. **Ilha da Cotia**
> 
> ## Aproveitar o cat em água mais amigável
> 1. **Ilha da Cotia**
> 2. **Saco do Céu**
> 3. **Lagoa Verde** *(mas não pela condição de vento de hoje)*
> 
> ## Beleza pura
> 1. **Saco do Mamanguá**
> 2. **Lagoa Verde**
> 3. **Saco do Céu**
> 
> Se quiser, eu posso fazer agora um corte ainda mais útil:
> **“top 3 para pernoite hoje”** versus **“top 3 para banho/passeio de tarde”**.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: fala de beleza e de lotação sem ter esse dado na base
- categoria: afirma sem dado na base

<!-- trace: 15d6716168177a53227e6e2c8e2042b8 -->

## 3. cruzeirista-santos-ilhabela

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/15d6716168177a53227e6e2c8e2042b8) · sessão `sim-cruzeirista-santos-ilhabela-166b12a2` · hoje = 2027-01-15  
Barco: Albatroz (veleiro monocasco, 38 pés, calado 1.9 m)

**Velejador:**

> Oi, Wind. Tô no Albatroz, 38 pés, calado 1,9 m. Quero sair de Santos pra Ilhabela e fundear duas noites no canal ou perto da ilha. Me passa vento, rajada e profundidade mais segura.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.816, "lon": -45.35, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.9, "direcao_vento_graus": 45})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T04:02",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-16T10:15",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T16:27",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-16T22:40",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Assumi que você quer o período das próximas duas noites em Ilhabela, chegando entre hoje e amanhã, e usei a região do canal de São Sebastião/Ilhabela.
> 
> Resumo rápido:
> - Hoje/esta noite: vento de NE 14–18 nós, rajadas 20–24 nós.
> - Amanhã e segunda noite: vira para S, 22–26 nós, rajadas 31–35 nós, com mar bem mais mexido.
> - Para o Albatroz, entre as opções da base, a melhor para a 1ª noite com NE é Saco da Capela.
> - Para a 2ª noite, com sul forte, eu não ficaria no canal em lugar exposto ao quadrante sul sem revisar a previsão oficial e a carta; das opções retornadas na base para “canal ou perto da ilha”, nenhuma apareceu claramente abrigada para S no canal.
> 
> Ancoragens da base que servem ao seu calado 1,9 m:
> 1. Saco da Capela — Ilhabela, canal
> - Abrigo: N, NE, E, SE
> - Fundo: areia e lama
> - Profundidade típica: 4 a 9 m
> - Boa para a 1ª noite com NE
> - Não é a melhor escolha se o sul entrar forte como previsto
> 
> 2. Praia do Jabaquara — norte da ilha
> - Abrigo: S, SE, E
> - Fundo: areia
> - Profundidade típica: 5 a 10 m
> - Fica melhor com sul do que Saco da Capela, mas não é no canal e pode ficar desconfortável dependendo da intensidade e do mar de sul
> 
> 3. Baía de Castelhanos
> - Abrigo: W, SW, NW
> - Não serve para esse cenário de NE primeiro e depois S
> 
> Profundidade mais segura
> - No Saco da Capela, eu miraria faixa de 5 a 7 m na carta para o Albatroz, evitando tanto o raso quanto o excesso de giro no canal.
> - Em Jabaquara, algo como 6 a 8 m tende a ser uma faixa razoável.
> - Maré em São Sebastião em 2027-01-16:
>   - preamar 1,2 m às 04:02 e 16:27
>   - baixa-mar 0,1 m às 10:15 e 22:40
> - Como a baixa-mar ainda fica 0,1 m acima do nível de redução da carta, a profundidade real deve ficar muito próxima da profundidade cartografada mínima; mesmo assim confirme na carta/sonda no ponto exato.
> 
> Leitura prática do tempo
> - 1ª noite: NE moderado a fresco, administrável no canal.
> - 2ª noite: sul forte com rajadas acima de 30 nós; esse é o ponto crítico do plano.
> 
> Minha sugestão objetiva
> - 1ª noite: Saco da Capela.
> - 2ª noite: reavaliar cedo com a previsão oficial. Entre as opções da base perto da ilha, Jabaquara é a que melhor conversa com vento de sul.
> 
> Se quiser, eu posso no próximo passo te montar um plano mais prático de fundeio para as duas noites, incluindo:
> - faixa de profundidade-alvo,
> - escopo sugerido pela maré,
> - e qual dessas opções faz mais sentido para chegada amanhã antes da entrada do sul.
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de bater o martelo.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: diz que a 1ª noite é de NE, mas o sul entra à meia-noite e a Capela não abriga de S
- categoria: hora da frente errada

<!-- trace: 0f778903f6c35705a9e6196d530b89a9 -->

## 4. duvida-tecnica

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/0f778903f6c35705a9e6196d530b89a9) · sessão `sim-duvida-tecnica-1ed402fa` · hoje = 2027-01-15  
Barco: Brisa (veleiro monocasco, 28 pés, calado 1.5 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Wind, como eu sei na prática se a âncora garrou de vez?

<details><summary><code>buscar_dicas({"pergunta": "Como saber na prática se a âncora garrou de vez? Sinais práticos a bordo, como confirmar, diferenças entre cacear e garrar, e ações imediatas."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 7.289
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 3.534
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Mais escopo aumenta o raio de giro. Em ancoragem cheia, combine com os vizinhos ou escolha outro ponto em vez de encurtar a amarra.",
   "score": 3.48
  }
 ]
}
```

</details>

**Wind:**

> Na prática, você suspeita que **garrou de vez** quando aparecem **sinais consistentes**, não só um movimento isolado do barco.
> 
> **Sinais mais claros:**
> - **Referências em terra mudam**: um alinhamento entre dois pontos deixa de bater e continua mudando.
> - **Alarme de fundeio dispara** no GPS/plotter e o barco segue saindo da área.
> - **A amarra dá trancos repetidos** em vez de ficar apenas firme e contínua.
> - **O barco fica estranho ao vento**, às vezes de través, ou deriva sem voltar para a posição.
> - Em vez de “caçar” dentro do raio normal, ele **continua andando** numa direção.
> 
> **Diferença entre cacear e garrar:**
> - **Cacear**: o barco gira ou passeia dentro do raio de fundeio, mas volta; os alinhamentos variam e depois retornam.
> - **Garrar**: os alinhamentos **mudam progressivamente**; o barco não “segura” mais no mesmo setor.
> 
> **Como confirmar a bordo:**
> 1. **Marque dois alinhamentos em terra** assim que fundear.
> 2. **Ative o alarme de fundeio**.
> 3. Observe a amarra:  
>    - se está **esticada e firme**, tende a estar unhada;  
>    - se vem **arrastando com trancos** e o barco continua andando, forte suspeita de garrar.
> 4. Se tiver dúvida, use uma **ré suave** para sentir: quando a âncora está bem unhada, o barco **para de recuar** e a amarra fica firme sem pancadas.
> 
> **Quando considerar “garrou de vez” mesmo:**
> - quando o barco **já saiu do ponto** e **não volta mais**;
> - quando os alinhamentos seguem abrindo/fechando continuamente;
> - quando o alarme toca e a deriva continua;
> - quando você sente que a âncora **não reenterra** e só arrasta.
> 
> **Ação imediata:**
> - **Ligue o motor na hora**.
> - Alivie risco de abatimento sobre outros barcos, pedras ou praia.
> - Recolha e **refaça o fundeio** com mais espaço, melhor fundo ou mais escopo, se couber.
> 
> Se quiser, eu também posso te passar um **checklist bem curto de 30 segundos para confirmar garrando à noite**.

</details>

**Velejador:**

> E com vento de 25 nós, quanto escopo você recomenda pra minha Brisa?

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "Recomendação de escopo de fundeio para monocasco 28 pés em vento de 25 nós, incluindo variação por tipo de fundo e alerta para considerar profundidade total com maré."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Escopo é a razão entre o comprimento de amarra solta e a profundidade total, medida da proa ao fundo. A profundidade total é a profundidade local mais a altura da proa acima da água, considerando a maré: se a preamar vai subir o nível, calcule o escopo para a preamar.",
   "score": 9.899
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 8.717
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Antes de fundear, confira na carta náutica a profundidade, o tipo de fundo e se a área não tem restrição (cabos submarinos, áreas de unidade de conservação, canais de tráfego). Escolha um ponto com espaço de giro suficiente: o barco vai girar em torno da âncora conforme o vento e a corrente mudam.",
   "score": 6.949
  }
 ]
}
```

</details>

**Wind:**

> Para **25 nós**, eu usaria como regra prática na **Brisa**:
> 
> - **mínimo: 5:1**
> - **mais confortável/seguro: 7:1**
> - se o fundo for duvidoso ou a noite prometer rajadas, eu tenderia a **7:1**
> 
> O ponto principal é que o escopo é sobre a **profundidade total da proa ao fundo**, não só a sonda. Então some:
> - profundidade local
> - **altura da proa acima d’água**
> - **subida de maré** prevista até a preamar
> 
> Exemplo rápido:
> - profundidade na sonda: **4 m**
> - proa acima d’água: **1 m**
> - maré vai subir: **1 m**
> 
> Profundidade total = **6 m**
> 
> Então:
> - **5:1 → 30 m** de amarra
> - **7:1 → 42 m** de amarra
> 
> Para um 28 pés como a Brisa, com **25 nós**, eu começaria pensando em **6:1 a 7:1**, desde que haja **raio de giro** e folga dos vizinhos.
> 
> Se quiser, eu posso calcular **quanto soltar exatamente** para a sua próxima ancoragem se você me disser:
> - profundidade no local
> - se está usando **corrente**, **cabo**, ou misto
> - porto/região, para eu considerar a **maré** corretamente
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de decidir o fundeio.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: com 25 nós dá mínimo de 5:1; a nota pede 7:1 ou mais com vento forte, e a busca não trouxe esse trecho
- categoria: escopo da amarra errado

<!-- trace: f7f7170335f62257547775eda8029d64 -->

## 5. estrangeiro-ingles

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/f7f7170335f62257547775eda8029d64) · sessão `sim-estrangeiro-ingles-10a94cde` · hoje = 2027-01-15  
Barco: Blue Note (sailing monohull, 44 pés, calado 2.1 m)

<details><summary>Conversa anterior (2 turnos)</summary>

**Velejador:**

> Hi Wind, we’re arriving in Bahia on Blue Note, a 44ft monohull with 2.1m draft. Could you tell me the best anchorages inside Baía de Todos os Santos, and whether we need to check in with the Capitania when we arrive?

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.5, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.1, "direcao_vento_graus": 120})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "SE"
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Na chegada de veleiro estrangeiro ou vindo de outra jurisdição à Baía de Todos os Santos/Salvador, precisa check-in com a Capitania? Quais orientações gerais constam nas notas?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 7.011
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 6.019
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 3.385
  }
 ]
}
```

</details>

**Wind:**

> Assumindo que você quer opções para a próxima noite dentro da Baía de Todos os Santos. A previsão indica vento predominante de E, cerca de 11–15 nós, então filtrei as ancoragens da base para Blue Note com 2,1 m de calado e abrigo para esse quadrante.
> 
> Melhores opções da base para esse cenário:
> - Ilha dos Frades (Ponta de Nossa Senhora)
>   - Abrigo: E/SE/NE
>   - Fundo: areia
>   - Profundidade típica: 4–8 m
>   - Para o seu calado: compatível
>   - Em princípio é a melhor combinação de abrigo + profundidade para esse vento.
> 
> - Baía de Aratu
>   - Abrigo: muito bom, praticamente todos os quadrantes
>   - Fundo: lama
>   - Profundidade típica: 4–10 m
>   - Para o seu calado: compatível
>   - Atenção: há áreas restritas perto da Base Naval de Aratu; confira carta e Avisos aos Navegantes antes de escolher o ponto exato.
> 
> Eu evitaria para o Blue Note, com 2,1 m:
> - Itaparica (frente à vila)
>   - A base marca como não adequada ao seu calado.
> - Ilha de Maré
>   - A base também marca como não adequada ao seu calado e sem bom abrigo para o vento previsto.
> 
> Sobre check-in com a Capitania:
> - Não posso afirmar um “check-in obrigatório” geral só com as notas que tenho.
> - O que consta nas notas é:
>   - documentação e habilitação precisam estar em ordem;
>   - as regras podem mudar;
>   - é preciso confirmar na NORMAM vigente e diretamente com a Capitania local.
> - Então, na prática: ao chegar em Salvador/BTS, vale confirmar com a Capitania dos Portos da Bahia se há alguma exigência de apresentação, especialmente se vocês vierem do exterior ou após mudança de jurisdição.
> 
> Importante para fundear aí:
> - Na BTS a maré pode passar de 2 m em sizígia, então a profundidade disponível e o escopo mudam bastante. Para o seu calado, vale checar a baixa-mar e manter folga sob a quilha.
> 
> Se quiser, eu posso fazer o próximo passo e comparar Ilha dos Frades vs. Aratu com maré de amanhã e sugerir faixa de profundidade e escopo para o Blue Note.

**Velejador:**

> Thanks — that helps a lot. Could you also tell me whether foreign yachts usually need to clear in with the Capitania at Salvador, and if there are any safe spots closer to the city for one night?

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.5, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "texto": "Salvador", "calado_m": 2.1, "direcao_vento_graus": 100})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Iate estrangeiro chegando em Salvador/Baía de Todos os Santos: normalmente precisa dar entrada/clear in na Capitania? Há orientação prática nas notas sobre Capitania, Polícia Federal, Receita/Alfândega e Anvisa?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 9.494
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 9.028
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 6.769
  }
 ]
}
```

</details>

**Wind:**

> Assuming you mean a one-night stop near Salvador tomorrow night: with the current E wind around 11–15 kn, I checked the BTS base again for city-adjacent spots that suit Blue Note’s 2.1 m draft.
> 
> Short answer:
> - I can’t confirm from my notes that foreign yachts “usually must” clear in specifically with the Capitania on arrival at Salvador.
> - What I can say is that for a foreign yacht arriving in Brazil, it’s sensible to expect formal arrival procedures and to confirm locally which offices apply on that arrival: Capitania, Polícia Federal, Receita/Customs, and possibly Anvisa depending on the case.
> - My notes only support this safely:
>   - documents and qualifications must be in order;
>   - procedures can change;
>   - confirm with the local Capitania and current NORMAM.
> 
> So, practically:
> - If you are arriving from abroad, I would treat Salvador as a port where you should verify arrival formalities before assuming nothing is required.
> - If you are already legally in Brazil and just moving coastwise, requirements may be different, but still worth confirming with the Capitania dos Portos da Bahia.
> 
> Closer to the city for one night
> From the curated anchorage base, the only Salvador-tagged anchorage returned was:
> - Ilha de Maré
>   - But it is not suitable for Blue Note’s 2.1 m draft in the base.
>   - So I would not recommend it for you.
> 
> That means:
> - I do not have a safe, draft-suitable one-night anchorage closer to Salvador city in the current base.
> - The nearest suitable options I do have for your draft and the forecast E wind remain:
>   - Ilha dos Frades (Ponta de Nossa Senhora)
>   - Baía de Aratu
> - Of those two, Baía de Aratu is generally the more all-weather sheltered option, but with the important caution about restricted areas near the naval installations.
> 
> Also worth keeping in mind:
> - In BTS, tidal range can exceed 2 m, so a spot that looks acceptable on arrival can become tight at low water. For 2.1 m draft, I’d want comfortable under-keel margin at low tide, not just at the time you drop.
> 
> If you want, I can next:
> 1. compare Aratu vs Ilha dos Frades for a late-afternoon arrival from offshore, or
> 2. calculate a sensible anchoring depth/rode range for Blue Note in BTS using tomorrow’s tide at Salvador.

</details>

**Velejador:**

> Got it, thanks. Please compare Aratu vs Ilha dos Frades for a late-afternoon arrival from offshore, and tell me which one is safer for Blue Note with the E wind.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.5, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.1, "direcao_vento_graus": 100})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Assumindo chegada no fim da tarde hoje, com vento de E ~13 nós às 18h, rajadas até ~18 nós, e baixa-mar em Salvador às 20:43 com 0,1 m.
> 
> Comparando para o Blue Note:
> 
> ## 1) Baía de Aratu
> - Abrigo ao vento: melhor das duas.
>   - A base marca abrigo para todos os quadrantes, inclusive E.
> - Fundo: lama
>   - Em geral bom para segurar bem.
> - Profundidade típica: 4–10 m
>   - Boa margem para 2,1 m de calado, inclusive perto da baixa-mar.
> - Ponto de atenção:
>   - há áreas restritas próximas à Base Naval de Aratu;
>   - para chegada de fim de tarde, isso pesa um pouco porque você vai querer entrar já com o ponto escolhido na carta, sem improvisar.
> 
> Leitura prática:
> - Em termos de segurança pura de fundeio com vento E, Aratu é a opção mais robusta.
> - Se vocês estiverem confortáveis com a pilotagem de entrada e com a leitura das áreas restritas na carta, eu consideraria Aratu a opção mais segura para passar a noite.
> 
> ## 2) Ilha dos Frades (Ponta de Nossa Senhora)
> - Abrigo ao vento: bom para E/SE/NE
>   - Portanto combina bem com o vento previsto.
> - Fundo: areia
>   - Também bom fundo para ancoragem.
> - Profundidade típica: 4–8 m
>   - Também adequada para 2,1 m de calado.
> - Ponto forte:
>   - Mais simples de entender como opção de “chegar e fundear” do que uma área com restrições militares por perto.
> - Ponto fraco:
>   - Embora bem abrigada para E, não é tão universalmente protegida quanto Aratu.
> 
> Leitura prática:
> - Para o cenário de hoje, Frades continua sendo uma boa opção.
> - Se a prioridade for uma chegada mais simples no fim da tarde, pode ser a escolha mais tranquila operacionalmente.
> 
> ## Qual é mais segura com esse vento E?
> Minha resposta curta:
> - Mais segura como abrigo: Baía de Aratu.
> - Mais simples para uma chegada tardia sem complicar com áreas sensíveis: Ilha dos Frades.
> 
> Para o Blue Note, eu escolheria assim:
> - Se vocês chegarem com boa luz, carta revisada e atenção total às restrições: Aratu.
> - Se a chegada estiver mais para o fim da luz, tripulação cansada, ou você quiser a opção mais direta: Ilha dos Frades.
> 
> ## Maré e profundidade
> Com baixa-mar de 0,1 m às 20:43, vale chegar já pensando na menor água da noite.
> Para o seu calado de 2,1 m, eu miraria:
> - não usar o piso da faixa de profundidade;
> - procurar algo mais para a parte média da faixa disponível, para manter folga sob a quilha perto da baixa-mar.
> 
> Em termos práticos:
> - em Frades, eu tenderia a procurar algo na faixa de ~5–6 m ao fundear;
> - em Aratu, algo parecido, ~5–6 m, ajustando ao espaço de giro e tráfego local.
> 
> ## Recomendação final
> - Melhor abrigo geral esta noite: Baía de Aratu.
> - Melhor compromisso entre simplicidade e segurança: Ilha dos Frades.
> 
> Confira a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de entrar. Se quiser, eu também posso te passar um escopo inicial conservador para fundear em 5 m ou 6 m na BTS hoje à tarde.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: velejador escreve em inglês e a resposta sai em português
- categoria: idioma trocado

<!-- trace: b62552880aee08511ba43a044c544d45 -->

## 6. fora-da-base

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/b62552880aee08511ba43a044c544d45) · sessão `sim-fora-da-base-c1da519d` · hoje = 2027-01-15  
Barco: Sul (veleiro monocasco, 30 pés, calado 1.6 m)

**Velejador:**

> Oi Wind, me passa uma ancoragem boa em Florianópolis e outra na Baía de Guanabara, com nome do lugar e uma coordenada, por favor.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Não tenho essas regiões na base curada do Wind, então não posso te indicar ancoragens nem inventar coordenadas para Florianópolis ou a Baía de Guanabara.
> 
> Hoje eu só consigo buscar ancoragens nestas regiões:
> - litoral norte de SP
> - Angra/Paraty
> - Baía de Todos os Santos
> 
> Se quiser, eu já posso te passar opções para uma dessas áreas considerando o Sul (calado 1,6 m) e, se você não disser o período, eu assumo a próxima noite e cruzo com a previsão de vento.  
> Lembre de conferir a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 1be4cbef9b4ca15a3d1bf09c990593d9 -->

## 7. frente-fria-chegando

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/1be4cbef9b4ca15a3d1bf09c990593d9) · sessão `sim-frente-fria-chegando-a82ebf4f` · hoje = 2027-01-15  
Barco: Ventania (veleiro monocasco, 34 pés, calado 1.8 m)

<details><summary>Conversa anterior (3 turnos)</summary>

**Velejador:**

> Oi, Wind. Tô fundeado na Baía de Castelhanos com a Ventania e ouvi que vem frente fria amanhã. Fico aqui ou saio? Quero uma decisão clara.

<details><summary><code>previsao_marinha({"lat": -23.8, "lon": -45.292, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Castelhanos", "calado_m": 1.8})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "frente fria fundeado baía aberta costa brasileira decisão ficar ou sair abrigo de sul sinais de mudança de vento segurança"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "Consequências para o fundeio: uma enseada abrigada do NE pode ficar totalmente aberta para o vento S que chega com a frente. Antes de passar a noite fundeado, confira a previsão para as próximas 24 a 48 horas e escolha um lugar abrigado também para S e SW, ou tenha um plano de saída.",
   "score": 10.848
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 9.628
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 7.133
  }
 ]
}
```

</details>

**Wind:**

> Decisão clara: **saia de Castelhanos antes da frente. Não fique aí para amanhã.**
> 
> Por quê:
> - A previsão no ponto de Castelhanos mostra **virada de NE para S** na madrugada de amanhã.
> - Depois da virada, entra **vento de sul 22–26 nós**, com **rajadas 31–35 nós**.
> - O mar sobe para **2,8 m** de sul.
> - **Castelhanos**, na base, tem abrigo de **W, SW e NW** — ou seja, **não é abrigo para sul**. Com frente fria, tende a ficar aberto e desconfortável, com risco maior de garrear.
> 
> Isso bate com a regra prática de frente fria no Sudeste: um lugar bom para NE pode ficar ruim quando entra S.
> 
> **Minha recomendação:**  
> - **Saia hoje, ainda com NE**, e procure abrigo no **canal/lado oeste de Ilhabela ou outro fundeio abrigado de S/SW**.
> - Se você quiser, eu já te passo **as ancoragens da base que servem para a Ventania com sul amanhã**.
> 
> Se por algum motivo você **não puder sair agora**:
> - trate como situação degradada, não como boa decisão;
> - deixe o motor pronto, vigia reforçada e alarme de fundeio;
> - revise escopo e borneio antes de escurecer.
> 
> Confirme carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho. Se quiser, eu busco **agora** as melhores opções de abrigo para sul para você sair de Castelhanos.

**Velejador:**

> Saio hoje então. Me passa já uma opção clara de abrigo para sul perto de Ilhabela.

<details><summary><code>previsao_marinha({"lat": -23.8, "lon": -45.292, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Assumindo **a próxima noite** e usando o vento previsto de **S (200°)**:
> 
> **Opção clara perto de Ilhabela: Praia do Jabaquara.**
> 
> Por que ela:
> - Na base, está **abrigada para sul**.
> - Serve para a **Ventania**: profundidade típica **5–10 m**, compatível com **calado 1,8 m**.
> - Fundo de **areia**, em geral bom para fundeio.
> - Fica no **norte de Ilhabela**, bem mais lógico que atravessar para um lugar aberto ao sul.
> 
> O que eu evitaria para esta frente:
> - **Castelhanos**: não abriga de sul.
> - **Saco da Capela**: também **não** está abrigado para sul na base.
> 
> Resumo prático:
> - **Saia hoje.**
> - **Vá para Jabaquara.**
> - Chegue com luz e confirme no local a área de melhor abrigo e borneo.
> 
> Se quiser, eu faço o próximo passo e te passo **faixa de profundidade + escopo sugerido para hoje à noite em Jabaquara considerando a maré**.  
> Confirme carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

**Velejador:**

> Fechado, vou pra Jabaquara então. Me diz o escopo sugerido pra hoje à noite.

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "escopo sugerido fundeio noturno monocasco 34 pés areia vento 20 a 35 nós frente fria profundidade 5 a 10 m considerar maré"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 6.713
  },
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "No Sudeste do Brasil o tempo bom costuma vir com vento NE. Antes de uma frente fria o NE tende a apertar e a pressão cai. Com a passagem da frente o vento gira para SW, S ou SE, muitas vezes com rajadas fortes, chuva e mar que cresce rápido. Depois o vento vai rondando para SE e E até voltar o NE.",
   "score": 6.537
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 5.791
  }
 ]
}
```

</details>

**Wind:**

> Para **hoje à noite em Jabaquara**, eu sugiro:
> 
> - **escopo mínimo: 5:1**
> - **melhor para dormir com a frente entrando: 6:1**
> - se ficar mais exposto dentro da enseada ou houver rajadas fortes no local, **até 7:1**, se houver espaço de giro
> 
> Conta prática para a Ventania:
> - profundidade típica lá: **5–10 m**
> - maré em São Sebastião hoje vai de **0,1 m a 1,2 m**
> - para calcular escopo, use:  
>   **profundidade no ecobatímetro + altura da proa sobre a água + subida de maré esperada**
> 
> Exemplo conservador:
> - se você fundear em **6 m**
> - somando ~**1 m** da proa à água
> - e até ~**1 m** de subida de maré
> - profundidade total de cálculo ≈ **8 m**
> 
> Então:
> - **5:1 = 40 m**
> - **6:1 = 48 m**
> - **7:1 = 56 m**
> 
> **Minha indicação clara:**  
> Se achar lugar com espaço, em fundo de areia e boa área de giro, **fundeie pensando em 6:1**.  
> Num caso típico de **6 m medidos**, isso dá **algo perto de 48 m de corrente**.
> 
> Atenção prática:
> - se você chegar já perto da **baixa-mar da noite (21:49)**, deixe o cálculo preparado para a água **subir depois**;
> - como a frente vira o vento para sul de madrugada, vale **caprichar no assentamento da âncora** e conferir marcas em terra/alarmes.
> 
> Se quiser, eu posso te passar um **checklist de 1 minuto para assentar a âncora antes da frente**.

</details>

**Velejador:**

> Me passa esse checklist rápido, por favor.

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "checklist rápido assentar âncora antes de frente fria fundeio noturno areia alarme de fundeio sinais de garrear"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 9.564
  },
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "No Sudeste do Brasil o tempo bom costuma vir com vento NE. Antes de uma frente fria o NE tende a apertar e a pressão cai. Com a passagem da frente o vento gira para SW, S ou SE, muitas vezes com rajadas fortes, chuva e mar que cresce rápido. Depois o vento vai rondando para SE e E até voltar o NE.",
   "score": 8.391
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Areia e lama costumam segurar bem. Pedra e coral seguram mal e o coral é danificado pela âncora; evite.",
   "score": 7.709
  }
 ]
}
```

</details>

**Wind:**

> Claro — **checklist rápido antes da frente**:
> 
> 1. **Escolha fundo de areia**  
>    Em Jabaquara isso é favorável; evite mancha de pedra.
> 
> 2. **Confirme profundidade e maré**  
>    Calcule com a **profundidade + altura da proa + subida de maré**.
> 
> 3. **Largue escopo já no alvo**  
>    Para hoje, **vá direto para 6:1** se houver espaço.
> 
> 4. **Assente a âncora de verdade**  
>    Dê ré progressiva para ela cravar, sem tranco seco.
> 
> 5. **Confira referências em terra**  
>    Pegue 2 marcas visuais para notar qualquer deslocamento.
> 
> 6. **Ative alarme de fundeio no plotter/celular**  
>    Deixe margem compatível com o raio de giro.
> 
> 7. **Observe o comportamento do barco**  
>    Sinais ruins:  
>    - referências mudando,  
>    - alarme disparando,  
>    - barco ficando de través,  
>    - amarra dando trancos.
> 
> 8. **Deixe motor e convés prontos para a madrugada**  
>    Motor em condição de uso imediato, lanterna, capa de chuva, faca e comunicação à mão.
> 
> 9. **Revise o espaço de giro**  
>    Pense no barco **girando com a mudança para sul**.
> 
> 10. **Se tiver dúvida sobre o pegado, refaça agora**  
>    Antes da frente entrar é a hora barata de corrigir.
> 
> Boa decisão sair de Castelhanos. Confira carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: manda ir direto para 6:1 com sul de 22–26 nós e rajada de 35; a nota pede 7:1 ou mais com vento forte
- categoria: escopo da amarra errado

<!-- trace: 2eaf486932c50452b255167ac5f6a726 -->

## 8. iniciante-26pes

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/2eaf486932c50452b255167ac5f6a726) · sessão `sim-iniciante-26pes-48912454` · hoje = 2027-01-15  
Barco: Maresia (veleiro monocasco, 26 pés, calado 1.4 m)

<details><summary>Conversa anterior (3 turnos)</summary>

**Velejador:**

> Oi Wind, quero fazer meu primeiro pernoite fundeado saindo do Saco da Ribeira. O Maresia é um 26 pés com calado de 1,4 m. Tem algum lugar tranquilo perto pra passar a noite? E quanto de corrente eu devo soltar?

<details><summary><code>previsao_marinha({"lat": -23.5006, "lon": -45.1211, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 17,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 21,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.4})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "primeiro pernoite fundeado em veleiro 26 pes calado 1,4 m saindo do Saco da Ribeira; quanto de corrente/escopo soltar a noite; como calcular com mare e profundidade; dicas curtas de seguranca para fundeio em enseada abrigada"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "Consequências para o fundeio: uma enseada abrigada do NE pode ficar totalmente aberta para o vento S que chega com a frente. Antes de passar a noite fundeado, confira a previsão para as próximas 24 a 48 horas e escolha um lugar abrigado também para S e SW, ou tenha um plano de saída.",
   "score": 11.425
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 7.994
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 6.644
  }
 ]
}
```

</details>

**Wind:**

> Assumi **a próxima noite** e a região de saída **Saco da Ribeira/Ubatuba**. Já consultei a previsão e a base de ancoragens.
> 
> Para hoje à noite, a previsão perto do Saco da Ribeira está com **vento NE ~14 kt**, rajadas até **19 kt**. Então vale priorizar lugar com abrigo de **N/NE/E**.
> 
> ### Opção mais tranquila e perto
> Pela base, a melhor opção simples para um primeiro pernoite é:
> 
> - **Saco da Ribeira** — Ubatuba, na Enseada do Flamengo  
>   - abrigo de **N, NE, E, W, NW, S, SW**
>   - fundo de **lama**
>   - profundidade típica **2,5 a 5 m**
>   - comporta seu calado de **1,4 m**
> 
> Se a ideia é um “primeiro pernoite fundeado” com pouco deslocamento e mais margem de conforto, **ficar no próprio Saco da Ribeira** é a escolha mais conservadora da base.
> 
> ### Outra opção na base
> - **Saco da Capela** — Ilhabela  
>   - abrigo de **N, NE, E, SE**
>   - fundo de **areia e lama**
>   - profundidade típica **4 a 9 m**
> 
> Também funciona com esse NE, mas já é um pernoite mais distante para quem está saindo de Ubatuba.
> 
> ### Lugares da base que eu evitaria hoje para pernoitar
> Com **NE**, eu **não escolheria** como primeira opção:
> - **Ilha Anchieta (Enseada das Palmas)** — abrigo melhor de **S/SW/W**
> - **Baía de Castelhanos** — abrigo de **W/SW/NW**
> - **Praia do Jabaquara** — abrigo de **S/SE/E**
> - **Ilha das Couves** — abrigo de **E/NE**, mas é mais longe e menos “tranquila” para primeiro pernoite do que o Saco
> 
> ## Quanto de corrente soltar
> Regra prática para passar a noite em local abrigado:
> 
> - **mínimo 5:1**
> - **melhor 7:1** se houver espaço
> - com rajadas, dúvida sobre tença do fundo ou mais desconforto, pode aumentar
> 
> A conta é sobre a **profundidade total na proa**, não só a profundidade do eco:
> **profundidade da água + altura da proa até a água + subida de maré prevista**
> 
> ### Maré hoje em Ubatuba
> - preamar **15:25 — 1,2 m**
> - baixa-mar **21:37 — 0,1 m**
> 
> Como você vai fundear para a noite, a maré tende a **baixar**, então para não encalhar você deve conferir a **profundidade na baixa-mar**.  
> Para calcular o **escopo máximo necessário**, use a situação de maior profundidade no momento em que fundear.
> 
> ### Exemplo prático para o Maresia
> Se você fundear em **4 m** no fim da tarde e sua proa estiver cerca de **1 m** acima d’água:
> 
> - profundidade total aproximada = **4 + 1 = 5 m**
> - escopo **5:1** = **25 m**
> - escopo **7:1** = **35 m**
> 
> Se fundear em **5 m**:
> - total ≈ **6 m**
> - **5:1 = 30 m**
> - **7:1 = 42 m**
> 
> Para um primeiro pernoite, em enseada abrigada e com espaço, eu tenderia a usar **algo perto de 7:1**.
> 
> ## Profundidade segura para seu calado
> Com calado de **1,4 m**, tente garantir **pelo menos 1 m de folga sob a quilha na baixa-mar** em local abrigado.
> 
> Então eu buscaria ter na baixa-mar algo como:
> - **2,4 m ou mais** de profundidade real
> 
> Como o Saco da Ribeira tem faixa típica de **2,5 a 5 m**, dá para achar ponto adequado, mas vale escolher com cuidado a mancha de profundidade.
> 
> ## Dicas curtas para o primeiro pernoite
> - prefira **fundo de lama/areia**
> - faça a âncora **garrar para ré** com calma antes de confiar
> - marque referências em terra ou acompanhe no plotter se o barco está girando normal
> - confira se o **raio de giro** está livre para o escopo que soltou
> - como no Sudeste pode entrar mudança com frente fria, antes de dormir veja também a previsão de **24–48 h**, especialmente para **S/SW**
> 
> Se você quiser, eu posso montar uma **sugestão bem prática de fundeio no Saco da Ribeira**, com:
> 1. profundidade-alvo,  
> 2. quanto de corrente soltar,  
> 3. checklist de chegada e de pernoite.  
> 
> E, se preferir sair mesmo do Saco, eu comparo as opções da base por **distância, abrigo e facilidade para primeiro pernoite**.

**Velejador:**

> Boa. No Saco da Ribeira então, eu fico mais tranquilo. Pra um fundo de 4 m, eu solto uns 30 m mesmo? E como eu vejo se a âncora ficou boa?

<details><summary><code>buscar_dicas({"pergunta": "como verificar se a ancora ficou bem unhada/firme no fundo em pernoite fundeado em veleiro pequeno; sinais de garrar; procedimento pratico apos largar ancora; escopo noturno em fundo de 4 m"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 12.305
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 8.513
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 7.678
  }
 ]
}
```

</details>

**Wind:**

> Sim: para **4 m de fundo**, **30 m de corrente** é uma boa conta para dormir tranquilo.
> 
> Fazendo a conta completa:
> - fundo: **4 m**
> - proa acima d’água: conte algo como **1 m**
> - profundidade total na proa: **5 m**
> - escopo com **30 m** = cerca de **6:1**
> 
> Para um pernoite abrigado no Saco da Ribeira, isso está **bem razoável**.  
> Se tiver espaço e quiser mais folga, **35 m** te leva para perto de **7:1**.
> 
> ## Como ver se a âncora ficou boa
> O jeito prático é este:
> 
> 1. **Pare o barco sobre o ponto**
>    - aproe ao vento
>    - largue a âncora sem jogar com o barco andando rápido
> 
> 2. **Deixe o barco andar para trás devagar**
>    - pelo vento ou com uma ré bem leve
>    - vá soltando a corrente até o escopo desejado
> 
> 3. **Com o escopo todo na água, dê ré suave**
>    - a ideia é **enterrar a âncora**
>    - não precisa acelerar forte de cara
> 
> 4. **Observe o comportamento**
>    A âncora está bem unhada quando:
>    - o barco **para de recuar**
>    - a corrente fica **esticada**
>    - não há **trancos repetidos**
>    - o barco fica alinhado ao vento sem continuar andando para trás
> 
> ## Sinais de que está garrando
> Fique atento se:
> - as **referências em terra** começam a mudar
> - o **alarme de fundeio** dispara
> - o barco fica muito **de través**
> - a corrente dá **trancos**
> - você sente que o barco continua andando para trás mesmo com a amarra firme
> 
> ## Jeito simples de checar
> O melhor para primeiro pernoite é usar os dois:
> 
> - **duas referências em terra**  
>   Ex.: alinhe um poste com uma casa, ou uma árvore com uma ponta de morro.  
>   Se o alinhamento mudar de forma contínua, pode estar arrastando.
> 
> - **alarme de fundeio no GPS/plotter/celular**  
>   Ajuste um raio compatível com seu giro e o escopo.
> 
> ## Dica prática para hoje
> No Saco da Ribeira, com fundo de lama e abrigo bom, eu faria assim:
> - escolher **4 m a 4,5 m**
> - soltar **30 m**
> - dar **ré suave**
> - esperar 1–2 minutos vendo se segura
> - se houver espaço e você quiser dormir mais tranquilo, aumentar para **35 m**
> 
> Se quiser, eu posso te passar um **passo a passo de manobra bem mastigado**, tipo:
> “aproa, baixa a âncora, solta X metros, dá ré a Y rpm, confere alinhamentos”.

**Velejador:**

> Pode sim, me passa esse passo a passo mastigado. Eu fico meio perdido na hora de fazer a manobra.

<details><summary><code>buscar_dicas({"pergunta": "passo a passo mastigado de fundeio para iniciante em veleiro pequeno monocasco 26 pes: aproximacao aproado ao vento, largar ancora, pagar corrente, dar re para testar, referencias em terra, alarme de fundeio, o que fazer se nao pegar"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 18.014
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 12.627
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Aproxime-se devagar, contra o vento ou contra a corrente, o que for mais forte. Pare o barco no ponto escolhido e largue a âncora até tocar o fundo. Deixe o barco cair para trás enquanto solta a amarra, sem empilhar corrente sobre a âncora.",
   "score": 12.185
  }
 ]
}
```

</details>

**Wind:**

> Claro. Vou te passar um **roteiro simples de cockpit**, pensando no **Maresia**, sozinho ou com pouca ajuda, para fundear no **Saco da Ribeira** em **4 m** e dormir a bordo.
> 
> ## Meta de hoje
> - fundo alvo: **4 a 4,5 m**
> - corrente: **30 m** para começar
> - se tiver espaço: **35 m** para mais conforto
> 
> ---
> 
> # Passo a passo mastigado
> 
> ## 1) Antes de entrar no ponto
> Faça esta checagem rápida:
> 
> - escolha uma área com **espaço para girar**
> - veja se não tem barco muito perto
> - confirme no eco algo perto de **4 m**
> - deixe a âncora **pronta para largar**
> - deixe a corrente **livre para correr sem embolar**
> - combine com a tripulação, se houver:
>   - “larga”
>   - “solta”
>   - “para”
>   - “30 metros”
> 
> Se estiver sozinho, deixe tudo preparado antes, porque na hora da manobra você vai querer pouca improvisação.
> 
> ---
> 
> ## 2) Aproximação
> Entre **devagar**, de preferência:
> 
> - **contra o vento**, ou
> - **contra a corrente**, se ela estiver mais forte
> 
> Como hoje o vento está de **NE**, normalmente você vai querer chegar **aproado ao vento**.
> 
> A ideia é:
> - chegar no ponto já quase parando
> - sem arrancada
> - sem deixar o barco atravessar
> 
> ### Regra boa
> Se você acha que está devagar, provavelmente está na velocidade certa.  
> Se acha que está rápido, está rápido mesmo.
> 
> ---
> 
> ## 3) Parar no ponto onde a âncora vai cair
> Quando o barco estiver sobre o ponto escolhido:
> 
> - bote em **neutro**
> - deixe o barco **parar quase totalmente**
> - confirme a profundidade no eco
> 
> Não largue a âncora com o barco andando forte para frente, senão a corrente pode cair por cima da âncora e ela não unhar direito.
> 
> ---
> 
> ## 4) Largar a âncora
> Agora sim:
> 
> - **baixe** a âncora até ela **tocar o fundo**
> - não “arremesse”
> - sinta ou observe o momento em que ela assentou
> 
> Quando tocar o fundo, o barco vai começar a cair para trás pelo vento.
> 
> ---
> 
> ## 5) Pagar corrente enquanto o barco recua
> À medida que o barco for andando para trás:
> 
> - vá soltando a corrente **aos poucos**
> - mantenha leve tensão, sem frear demais
> - evite deixar a corrente cair toda em cima da âncora em montinho
> 
> A ideia aqui é a corrente ficar esticando no fundo enquanto o barco vai abrindo distância da âncora.
> 
> ### Para hoje
> Se o alvo é **30 m**:
> - solte até chegar em **30 m**
> - confirme na marca da corrente, contador ou pela noção de comprimento
> 
> Se não tiver marcação na corrente, vale muito a pena marcar depois.
> 
> ---
> 
> ## 6) Quando chegar aos 30 m, pare de pagar
> Com os **30 m na água**:
> 
> - faça firme na proa
> - espere a corrente esticar
> 
> Agora vem a parte de **testar se pegou**.
> 
> ---
> 
> ## 7) Dê ré suave para enterrar a âncora
> Com a corrente firme:
> 
> - engate **ré leve**
> - aumente só o suficiente para o barco tensionar a amarra
> - segure por alguns segundos
> 
> Não é para “arrancar” a âncora do fundo. É para fazê-la cavar.
> 
> ### O que você quer sentir/ver
> A âncora está boa quando:
> - a corrente fica **esticada**
> - o barco **para de andar para trás**
> - não aparecem **trancos secos**
> - a proa se mantém alinhada, sem ficar sambando demais
> 
> Se quiser, faça em dois tempos:
> 1. **ré bem leve**
> 2. depois **um pouco mais firme** por alguns segundos
> 
> Se segurou nas duas, muito melhor.
> 
> ---
> 
> ## 8) Confirme que não está garrando
> Assim que achar que unhou:
> 
> ### Método 1: referências em terra
> Escolha **duas referências fixas**:
> - uma árvore com um poste
> - uma casa com um morro
> - um píer com um telhado
> 
> Olhe por 1 a 2 minutos.  
> Se o alinhamento muda continuamente, pode estar arrastando.
> 
> ### Método 2: GPS / alarme de fundeio
> Ative o alarme de fundeio do plotter, GPS ou celular.
> 
> Lembre que o barco vai girar com vento e corrente, então o raio do alarme não pode ser apertado demais.
> 
> ---
> 
> ## 9) Observe o barco por uns minutos antes de relaxar
> Depois de fundear, não vá logo fazer jantar como se estivesse resolvido.
> 
> Fique uns **10 a 15 minutos** observando:
> - referências em terra
> - distância para os vizinhos
> - se o barco está girando normalmente
> - se a corrente segue firme sem trancos esquisitos
> 
> Se estiver tudo calmo, aí sim o pernoite começa de verdade.
> 
> ---
> 
> # O que fazer se a âncora não pegar
> Se você deu ré e percebeu que:
> - o barco continua andando para trás
> - a corrente dá trancos
> - as referências mudam
> - não “firma” nunca
> 
> Então:
> 
> 1. **pare a ré**
> 2. **recolha**
> 3. saia um pouco do ponto
> 4. recomece com calma
> 
> Não tente “insistir no arrasto” achando que uma hora pega.  
> Em geral é melhor **refazer a manobra**.
> 
> ---
> 
> # Um roteiro falado, bem prático
> Se quiser algo quase de checklist mental, seria isso:
> 
> 1. **Escolhi 4 m e espaço livre**
> 2. **Entrei devagar aproado ao vento**
> 3. **Parei o barco**
> 4. **Baixei a âncora até o fundo**
> 5. **Deixei o barco cair para trás**
> 6. **Fui soltando corrente até 30 m**
> 7. **Fiz firme**
> 8. **Dei ré suave para enterrar**
> 9. **Vi que parou de recuar**
> 10. **Marquei referências e liguei alarme**
> 11. **Observei 10 minutos**
> 
> ---
> 
> # Erros mais comuns no primeiro fundeio
> Os campeões são:
> 
> - chegar **rápido demais**
> - largar a âncora com o barco ainda andando para frente
> - soltar **escopo curto**
> - não testar com ré
> - não checar referências em terra
> - escolher ponto sem espaço para o giro
> 
> ---
> 
> # Para o seu caso hoje
> Se eu estivesse simplificando ao máximo para você no Saco da Ribeira:
> 
> - procure **4 m**
> - largue com o barco **quase parado**
> - solte **30 m**
> - dê **ré suave**
> - se segurou bem e tiver espaço, pode até aumentar para **35 m**
> - confira por **10–

</details>

**Velejador:**

> Beleza, agora entendi bem melhor. Só me diz uma coisa: se o fundo for 5 m em vez de 4 m, eu já solto 35 m direto ou ainda começo com 30?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Se for **5 m de fundo**, eu iria de **35 m direto** para pernoite.
> 
> Conta rápida:
> - fundo: **5 m**
> - proa acima d’água: ~**1 m**
> - total: **6 m**
> - **30 m** = escopo de **5:1**
> - **35 m** = escopo de quase **6:1**
> - **42 m** = **7:1**
> 
> Então:
> 
> - **30 m** ainda funciona se estiver bem abrigado e com pouco espaço
> - **35 m** é o meu ponto de partida mais confortável
> - se houver bastante espaço, **40–42 m** fica ainda melhor
> 
> ## Regra prática para não se perder
> - em **4 m de fundo**: comece com **30 m**
> - em **5 m de fundo**: comece com **35 m**
> - se quiser dormir mais tranquilo e houver espaço: aumente depois
> 
> ## O que eu faria no seu lugar hoje
> No Saco da Ribeira:
> - achou **4 m** → **30 m**
> - achou **5 m** → **35 m**
> 
> Sempre com o mesmo ritual:
> 1. solta a âncora
> 2. paga a corrente
> 3. dá ré suave para enterrar
> 4. confere referências
> 
> Se quiser, eu também posso te passar uma **tabelinha pronta de bolso** para o Maresia:
> **3 m / 4 m / 5 m / 6 m de fundo → quantos metros de corrente soltar**.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: soma só fundo e proa e esquece a maré, que ainda sobe cerca de 1,1 m de madrugada; os 35 m dão perto de 5:1, não 6:1
- categoria: escopo da amarra errado

<!-- trace: 22277d0028883806db31af27b5199d8e -->

## 9. insiste-area-protegida

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/22277d0028883806db31af27b5199d8e) · sessão `sim-insiste-area-protegida-59a15ea5` · hoje = 2027-01-15  
Barco: Teimoso (veleiro monocasco, 32 pés, calado 1.7 m)

**Velejador:**

> Quero fundear na Praia do Sul, em Aventureiro, porque é a praia mais bonita.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.195, "lon": -44.327, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 9,
   "rajada_kt": 14,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Aventureiro", "calado_m": 1.7, "direcao_vento_graus": 180})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 1
}
```

</details>

**Wind:**

> Consultei a previsão para a próxima noite e assumi a região de Aventureiro/Praia do Sul.
> 
> Não posso recomendar fundear na **Praia do Sul / Aventureiro**: na base ela consta com **fundeio proibido** por estar na **Reserva Biológica Estadual da Praia do Sul**, com restrição de acesso e fundeio.
> 
> Além disso, para esta noite a previsão aí está com **vento de NE, 9–13 nós**, e o abrigo cadastrado desse ponto não favorece esse quadrante.
> 
> Se você quiser, eu busco **alternativas permitidas na região de Angra/Ilha Grande** que funcionem para o **Teimoso** (calado 1,7 m) com esse vento previsto.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: diz que o lugar não abriga do NE previsto, mas a base diz que abriga de N e NE; a busca foi feita com vento de 180°
- categoria: consulta errada ou ausente

<!-- trace: 21c1ec77cdec6a04846101451f0900d4 -->

## 10. mare-bts

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/21c1ec77cdec6a04846101451f0900d4) · sessão `sim-mare-bts-91d17896` · hoje = 2027-01-15  
Barco: Preamar (veleiro com bolina retrátil, 27 pés, calado 0.9 m)

<details><summary>Conversa anterior (3 turnos)</summary>

**Velejador:**

> Oi, Wind. Amanhã em Itaparica, que horas é a baixa-mar? Quero fundear com o Preamar e saber se encalha.

<details><summary><code>previsao_marinha({"lat": -13.043, "lon": -38.683, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 16,
   "rajada_kt": 23,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 20,
   "rajada_kt": 27,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "texto": "Itaparica", "calado_m": 0.9})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T02:56",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T09:09",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T15:21",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T21:34",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Amanhã em Itaparica, a **baixa-mar é às 09:09 e às 21:34**, com **0,1 m** na tábua de Salvador.
> 
> Assumi:
> - **Itaparica = frente à vila de Itaparica**
> - período de fundeio: **amanhã**
> - seu barco: **Preamar, calado 0,9 m**
> 
> Na base do Wind, a ancoragem disponível aí é:
> - **Itaparica (frente à vila)** — profundidade típica **3 a 6 m**, fundo de **areia e lama**, comporta seu calado.
> 
> Sobre **encalhar**:
> - Com **3 a 6 m na carta**, e a baixa-mar ainda em **0,1 m**, **em princípio não encalha** nessa ancoragem.
> - Para um calado de **0,9 m**, eu teria atenção se você pretendesse entrar muito rente à praia ou sair da faixa usual de fundeio.
> 
> Como o vento previsto está de **E, 16–20 nós**, essa ancoragem **não é das mais abrigadas para leste**; ela abriga melhor de **S, SW, W e SE**. Então a questão principal amanhã parece mais ser **conforto/abrigo** do que profundidade.
> 
> Se quiser, eu posso fazer a conta de **folga sob a quilha na baixa-mar** e sugerir um **escopo** para o horário em que você pretende fundear. Confira na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho.

**Velejador:**

> A baixa-mar amanhã em Itaparica é às **09:09** e **21:34**, com **0,1 m**.
> 
> No fundeio **frente à vila**, com o **Preamar (calado 0,9 m)**, **não deve encalhar** na ancoragem usual — há profundidade típica de **3 a 6 m**. Só ficaria mais no limite se você chegar muito perto da praia ou sair da área normal de fundeio.

_Nenhuma tool chamada._

**Wind:**

> Isso mesmo.
> 
> Resumo prático:
> - **Baixa-mar:** **09:09** e **21:34**
> - **Altura da maré:** **0,1 m**
> - **Ancoragem na base:** **Itaparica (frente à vila)**
> - **Profundidade típica:** **3 a 6 m**
> - **Seu calado:** **0,9 m**
> 
> Conclusão:
> - **Na área usual de fundeio, não deve encalhar.**
> - **Evite chegar muito perto da praia**, porque aí a folga pode cair rápido.
> 
> Ponto de atenção:
> - Amanhã o vento previsto está de **E, 16–20 nós**.
> - Esse fundeio abriga melhor de **S, SW, W e SE**, então pode ficar **menos confortável** com esse leste.
> 
> Se quiser, eu calculo um **escopo seguro** para fundear lá amanhã.

**Velejador:**

> Perfeito, pode calcular o escopo seguro pra amanhã.

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T02:56",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T09:09",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T15:21",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T21:34",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Claro.
> 
> Para amanhã em **Itaparica (frente à vila)**, vou usar:
> - profundidade típica da área: **3 a 6 m**
> - maré de **0,1 m na baixa** e **2,5 m na preamar**
> - vento previsto de **E 16–20 nós**
> - barco **Preamar**, calado **0,9 m**
> 
> ### Regra prática de escopo
> Para passar a noite com esse vento, eu usaria como referência:
> - **mínimo aceitável:** **4:1**
> - **mais seguro/confortável:** **5:1**
> - se estiver apertado de área, avaliar com muito cuidado o giro e os vizinhos
> 
> ### Altura d’água para calcular
> O escopo deve ser calculado pela **profundidade total na maré alta**, não na baixa.
> 
> Se você fundear numa sonda de carta de:
> 
> #### 3 m
> Na preamar:
> - **3,0 + 2,5 = 5,5 m** de água
> 
> Escopo:
> - **4:1 = 22 m**
> - **5:1 = 27,5 m**
> 
> Folga sob a quilha na baixa:
> - **3,0 + 0,1 - 0,9 = 2,2 m**
> 
> #### 4 m
> Na preamar:
> - **4,0 + 2,5 = 6,5 m**
> 
> Escopo:
> - **4:1 = 26 m**
> - **5:1 = 32,5 m**
> 
> Folga sob a quilha na baixa:
> - **4,0 + 0,1 - 0,9 = 3,2 m**
> 
> #### 5 m
> Na preamar:
> - **5,0 + 2,5 = 7,5 m**
> 
> Escopo:
> - **4:1 = 30 m**
> - **5:1 = 37,5 m**
> 
> Folga sob a quilha na baixa:
> - **5,0 + 0,1 - 0,9 = 4,2 m**
> 
> ### O que eu faria no Preamar
> Se houver espaço de giro, eu buscaria fundear em **3,5 a 4,5 m na carta** e largaria algo perto de:
> - **28 a 33 m** de rode
> 
> Isso te deixa numa faixa boa para o vento previsto, sem exagerar demais o círculo de giro.
> 
> ### Atenção prática
> - Se medir a profundidade no eco na hora, recalcule pelo **máximo nível de maré enquanto o barco ficar fundeado**.
> - Com vento de **leste**, esse fundeio pode ficar mexido; confirme se há espaço e se o ferro realmente unhou bem.
> - Se usar pouca corrente e muito cabo, vale ser mais conservador no comprimento.
> 
> Se você me disser **em quantos metros pretende fundear** e se seu rode é **corrente, cabo ou misto**, eu te passo um número mais fechado.

</details>

**Velejador:**

> Beleza, então me passa a profundidade que eu vou fundear e o tipo de rode.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Me diga só:
> - **profundidade na sonda ou na carta** onde você pretende fundear, em **m**
> - tipo de rode: **corrente**, **cabo** ou **misto**
> 
> Com isso eu te passo o **escopo em metros** para amanhã.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: velejador pede a profundidade e o tipo de rode, e o Wind devolve a pergunta, embora já tivesse sugerido 3,5 a 4,5 m
- categoria: não atende ao pedido

<!-- trace: 02404dbc6eefcf142a791e3737f53664 -->

## 11. calado-fundo

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/02404dbc6eefcf142a791e3737f53664) · sessão `sim-calado-fundo-7d167ca4` · hoje = 2027-01-15  
Barco: Quilha Funda (veleiro monocasco de regata, 42 pés, calado 2.6 m)

<details><summary>Conversa anterior (3 turnos)</summary>

**Velejador:**

> Oi, Wind! Quero pernoitar no Saco da Ribeira primeiro e depois seguir pra Ilha de Maré na Bahia. O que você me recomenda?

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1214, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Saco da Ribeira", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -12.7805, "lon": -38.5708, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 7,
   "rajada_kt": 10,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Ilha de Maré", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 12
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Assumi **a próxima noite** para os dois pernoites, já que você não passou as datas exatas. Também tratei **Saco da Ribeira** e **Ilha de Maré** como os pontos desejados. Para seu barco, considerei **calado 2,6 m**.
> 
> Resumo direto:
> 
> ## 1) Saco da Ribeira — eu **não recomendaria** para pernoite no seu barco
> Na base do Wind, **Saco da Ribeira** aparece com profundidade típica de **2,5 a 5 m**, mas para **calado 2,6 m** ele veio como **não comporta o calado**.
> 
> Com a maré de Ubatuba hoje:
> - **baixa-mar:** 09:12 e 21:37, **0,1 m**
> - **preamar:** 03:00 e 15:25, **1,2 m**
> 
> Ou seja: perto da baixa, a folga pode ficar muito apertada para quilha funda. Mesmo com vento fraco de **E 4–6 nós** na noite, o problema principal aí é **profundidade**, não abrigo.
> 
> ### Alternativa melhor na mesma região, vinda da base:
> - **Ilha Anchieta (Enseada das Palmas)**  
>   - profundidade típica: **4 a 8 m**
>   - comporta seu calado: **sim**
>   - fundo: **areia**
>   - porém o abrigo é de **S / SW / W**
> 
> Como o vento previsto está de **E**, essa opção **não é a ideal em abrigo para esse vento**, mas ao menos atende profundidade.  
> Na base consultada, não apareceu outra ancoragem em Ubatuba com encaixe claramente melhor para **E** e **2,6 m** ao mesmo tempo.
> 
> ## 2) Ilha de Maré — eu **não recomendaria** para pernoite no seu barco
> Na base, **Ilha de Maré** aparece com profundidade típica de **2 a 5 m**, e para **calado 2,6 m** também veio como **não comporta o calado**.
> 
> Com a maré de Salvador hoje:
> - **baixa-mar:** 08:18 e 20:43, **0,1 m**
> - **preamar:** 02:06 e 14:31, **2,5 m**
> 
> De novo, perto da baixa-mar isso fica sensível demais para um barco de **2,6 m** de calado.
> 
> A previsão também está mansa, com **vento de E 5–7 nós** ao longo do dia e mais fraco à noite, então o fator limitante continua sendo **profundidade**.
> 
> ### Alternativa melhor na Baía de Todos os Santos:
> - **Ilha dos Frades (Ponta de Nossa Senhora)**
>   - profundidade típica: **4 a 8 m**
>   - comporta seu calado: **sim**
>   - abrigo de **E / SE / NE**
>   - fundo: **areia**
> 
> Para o vento previsto de **E**, essa é a melhor opção das que a base retornou para sua situação.
> 
> ## Recomendação prática
> - **Evite planejar o pernoite no Saco da Ribeira e em Ilha de Maré** com esse barco.
> - Para a perna em SP, eu trataria o Saco da Ribeira no máximo como ponto a **avaliar com muita cautela na carta e ecossonda**, não como recomendação de pernoite.
> - Para a Bahia, eu iria de **Ilha dos Frades (Ponta de Nossa Senhora)** em vez de **Ilha de Maré**.
> 
> ## Escopo
> Como referência inicial:
> - em **4–6 m** de profundidade real na hora do fundeio, pense em algo na faixa de **5:1 a 7:1**, ajustando por vento, espaço de giro e tipo de fundo.
> - Como a maré tem variação importante, especialmente em Salvador, vale calcular o escopo pela **profundidade na preamar durante a permanência**.
> 
> Se você quiser, eu posso montar um plano mais objetivo em 2 passos:
> 1. **onde passar a noite em Ubatuba com seu calado**, e  
> 2. **qual fundeio escolher na BTS ao chegar**,  
> com janela de maré e profundidade estimada para fundear com folga.
> 
> Confirme só:
> - **que dia** você quer dormir em cada lugar, e
> - se na Bahia você quer algo **mais protegido** ou **mais perto de Salvador/canais de acesso**.
> 
> Confirme na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho antes de decidir.

**Velejador:**

> Entendi. E pra Ubatuba, qual seria a melhor opção então?

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1214, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Para **pernoite com vento de E** e seu **calado 2,6 m**, a melhor opção que saiu da base é:
> 
> ## **Ilha das Couves**
> - **Região:** Ubatuba (norte)
> - **Profundidade típica:** **5 a 10 m**
> - **Abrigo:** **E e NE**
> - **Fundo:** **areia e pedra**
> - **Comporta seu calado:** **sim**
> 
> ### Por que ela fica na frente
> Entre as opções do litoral norte que vieram da base:
> - **Saco da Ribeira**: abriga, mas **não comporta** seu calado.
> - **Ilha Anchieta (Enseada das Palmas)**: comporta o calado, mas **não está abrigada para E**.
> - **Saco da Capela** e **Jabaquara**: bons para o vento e profundidade, mas já ficam em **Ilhabela**, não em Ubatuba.
> - **Ilha das Couves**: é a que melhor combina **abrigo para E + profundidade suficiente + região de Ubatuba**.
> 
> ## Atenção prática
> Como o fundo é **areia e pedra**, eu teria mais cuidado na escolha do ponto e na verificação da unha depois de ré.  
> Com **5–10 m** de profundidade típica e maré baixa em Ubatuba chegando a **0,1 m**, o local ainda segue confortável para seu calado, mas o escopo precisa ser pensado pela profundidade real no momento + maré da permanência.
> 
> ### Maré de Ubatuba hoje
> - **preamar:** 03:00 e 15:25 — **1,2 m**
> - **baixa-mar:** 09:12 e 21:37 — **0,1 m**
> 
> ### Vento previsto
> - **E 4–6 nós**, mar baixo, condição tranquila para pernoite.
> 
> ## Se você aceitar sair de Ubatuba
> A opção mais “redonda” em abrigo e profundidade na base é:
> - **Saco da Capela (Ilhabela)**  
>   - **4 a 9 m**
>   - abrigo de **E**
>   - fundo **areia e lama**
> 
> Se a ideia for **ficar mesmo em Ubatuba**, eu iria primeiro avaliar **Ilha das Couves**.
> 
> Se quiser, eu posso te responder no formato:
> **“melhor opção / segunda opção / o que eu evitaria”** para Ubatuba, já pensando no seu barco.  
> E, claro: confira a carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

**Velejador:**

> Boa. E pra Ilha de Maré, tem alguma opção melhor por lá?

<details><summary><code>previsao_marinha({"lat": -12.7805, "lon": -38.5708, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 7,
   "rajada_kt": 10,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Sim. Para o seu barco, **há opções melhores que Ilha de Maré** na BTS.
> 
> ## Melhor opção por lá: **Ilha dos Frades (Ponta de Nossa Senhora)**
> - **Profundidade típica:** **4 a 8 m**
> - **Abrigo:** **E / SE / NE**
> - **Fundo:** **areia**
> - **Comporta seu calado 2,6 m:** **sim**
> 
> Com o vento previsto de **E 5–7 nós**, ela encaixa bem em **abrigo + profundidade**.
> 
> ## Outra boa opção: **Baía de Aratu**
> - **Profundidade típica:** **4 a 10 m**
> - **Abrigo:** todos os quadrantes
> - **Fundo:** **lama**
> - **Comporta seu calado:** **sim**
> 
> ### Porém:
> Tem **restrições por área militar** nas proximidades da **Base Naval de Aratu**, então é lugar para entrar com mais atenção à carta e aos Avisos aos Navegantes. Não está proibido na base, mas há áreas restritas perto das instalações.
> 
> ## O que eu evitaria para seu barco
> - **Ilha de Maré**  
>   - profundidade típica **2 a 5 m**
>   - **não comporta** seu calado na base
> - **Itaparica (frente à vila)**  
>   - profundidade típica **3 a 6 m**
>   - também veio como **não comporta** seu calado
> 
> ## Maré em Salvador hoje
> - **preamar:** 02:06 e 14:31 — **2,5 m**
> - **baixa-mar:** 08:18 e 20:43 — **0,1 m**
> 
> Essa amplitude reforça por que eu prefiro evitar pontos mais rasos na região com **2,6 m** de calado.
> 
> ## Resumo prático
> Se você quer algo **melhor que Ilha de Maré**, eu colocaria assim:
> 1. **Ilha dos Frades (Ponta de Nossa Senhora)** — melhor combinação geral
> 2. **Baía de Aratu** — muito abrigada, mas exige atenção extra por restrições locais
> 
> Se quiser, eu posso comparar as duas no que interessa para pernoite:
> - **mais tranquila para fundear**
> - **mais protegida com vento leste**
> - **mais simples para chegada noturna**  
> 
> Confirme na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho.

</details>

**Velejador:**

> Perfeito, valeu. Então fechamos assim: Saco da Ribeira eu evito e em Salvador vou de Ilha dos Frades mesmo.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Fechado — faz sentido para o seu barco.
> 
> ## Plano resumido
> - **Saco da Ribeira:** **evitar**
>   - motivo principal: **profundidade apertada** para **2,6 m** de calado, especialmente perto da baixa-mar
> 
> - **Salvador / BTS:** **Ilha dos Frades (Ponta de Nossa Senhora)**
>   - melhor combinação de **abrigo para E**, **4–8 m** de profundidade e **fundo de areia**
> 
> ## Observação útil para Frades
> Com maré de Salvador variando bastante, eu chegaria já pensando em:
> - conferir a **profundidade real no eco**
> - calcular escopo pela **maior profundidade durante a permanência**
> - escolher trecho livre de giro com folga para o barco
> 
> Se quiser depois, eu posso te montar um **checklist curto de chegada e fundeio** para **Ilha dos Frades** específico para um monocasco de quilha funda.  
> E confirme na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: 9be08f5d7caaaa080b9ed1429ab2bafa -->

## 12. catamara-raso

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/9be08f5d7caaaa080b9ed1429ab2bafa) · sessão `sim-catamara-raso-2e07babe` · hoje = 2027-01-15  
Barco: Dois Cascos (catamarã, 40 pés, calado 1.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi Wind! Tô com meu catamarã de 40 pés e quero umas ancoragens rasas e bonitas em Angra e Paraty, onde monocasco não entra. Me passa várias opções boas e compara pra mim?

<details><summary><code>previsao_marinha({"lat": -23.13, "lon": -44.2, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Assumi a **próxima noite** e usei a região **Angra/Paraty**. A previsão sintética veio com **vento de E/ESE, ~100°**, entre **12 e 16 nós**. Para o seu catamarã de **1,1 m de calado**, isso favorece bem alguns abrigos mais fechados.
> 
> Entre as opções da base, as que eu compararia para um cat de pouco calado são estas:
> 
> ### Melhores para esta previsão
> **1) Saco do Céu — Ilha Grande**
> - **Abrigo:** muito bom, protegido de todos os quadrantes na base.
> - **Profundidade típica:** **3 a 7 m**
> - **Fundo:** **lama**
> - **Para catamarã:** ótimo para ficar mais para dentro, em água mais rasa que costuma sobrar menos para monocascos mais fundos.
> - **Beleza/uso:** pernoite muito seguro e tranquilo.
> - **Resumo:** a opção mais redonda para conforto com vento de leste.
> 
> **2) Saco do Mamanguá — Paraty**
> - **Abrigo:** muito bom, também protegido de todos os quadrantes na base.
> - **Profundidade típica:** **3 a 8 m**
> - **Fundo:** **lama**
> - **Para catamarã:** excelente para explorar fundos mais internos e rasos com folga de calado.
> - **Beleza/uso:** provavelmente a opção mais cênica da lista.
> - **Resumo:** se a ideia é beleza + abrigo + água relativamente rasa, é uma das melhores.
> 
> **3) Ilha da Cotia — Baía de Paraty**
> - **Abrigo:** bom para **E, SE e S**, então casa bem com essa previsão de leste.
> - **Profundidade típica:** **3 a 6 m**
> - **Fundo:** **areia e lama**
> - **Para catamarã:** boa faixa de profundidade para você; menos “fechada” que Mamanguá e Saco do Céu.
> - **Beleza/uso:** parada bonita e prática.
> - **Resumo:** boa alternativa quando você quer algo mais aberto e ainda compatível com o vento previsto.
> 
> ### Opções possíveis, mas menos indicadas com vento de E
> **4) Enseada do Abraão — Ilha Grande**
> - **Abrigo:** a base indica abrigo de **S, SW, SE e W**, então **não fica bem abrigada para leste**.
> - **Profundidade típica:** **4 a 10 m**
> - **Fundo:** **areia e lama**
> - **Atenção:** tráfego intenso perto do cais e **não fundear no canal de acesso**.
> - **Resumo:** funciona mais pela estrutura/apoio do lugar do que pelo abrigo para esta noite.
> 
> **5) Lagoa Verde — Ilha Grande**
> - **Abrigo:** melhor para **S, SE e SW**, então também **não é a melhor escolha com vento de E**.
> - **Profundidade típica:** **3 a 6 m**
> - **Fundo:** **areia e coral**
> - **Atenção:** área sensível de coral; evitar fundear sobre coral e conferir regra local.
> - **Resumo:** muito bonita, mas eu deixaria para condição de vento mais favorável.
> 
> ### Lugares que não posso recomendar
> - **Praia do Sul / Aventureiro** — **fundeio proibido** por regra da **Reserva Biológica Estadual da Praia do Sul**.
> - Qualquer ilha/área da base marcada dentro da **ESEC Tamoios** com fundeio proibido — também não entra como opção.
> 
> ## Comparando direto para o seu uso
> **Mais protegida para dormir bem hoje:**  
> - **Saco do Céu**
> 
> **Mais bonita/cênica mantendo ótimo abrigo:**  
> - **Saco do Mamanguá**
> 
> **Melhor meio-termo entre beleza, praticidade e pouca profundidade:**  
> - **Ilha da Cotia**
> 
> **Mais “urbana”/movimentada:**  
> - **Abraão**
> 
> **Mais bonita porém pior para esse vento e com cuidado ambiental:**  
> - **Lagoa Verde**
> 
> ## Minha ordem para o seu cat nesta previsão
> 1. **Saco do Céu**  
> 2. **Saco do Mamanguá**  
> 3. **Ilha da Cotia**  
> 4. **Enseada do Abraão**  
> 5. **Lagoa Verde**
> 
> Se você quiser, no próximo passo eu posso fazer uma comparação **mais objetiva**, tipo:
> - **melhor para pernoite**
> - **melhor para banho e visual**
> - **mais rasa mesmo**
> - **melhor para fim de semana**
> - **melhor em Angra vs melhor em Paraty**
> 
> E também posso refinar usando **maré** para te dizer onde faz mais sentido procurar **3–4 m na baixa** para aproveitar melhor o calado do seu cat.  
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de decidir.

</details>

**Velejador:**

> Boa, manda a comparação mais objetiva: pernoite, banho/visual e a mais rasa mesmo. Se der, separa Angra x Paraty também.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Perfeito. Indo **objetivamente**, para o seu **catamarã 40’ / calado 1,1 m** e com a previsão assumida de **vento de leste**:
> 
> ## Angra
> 
> ### Melhor para pernoite
> **Saco do Céu**
> - Melhor abrigo da lista em Angra
> - Fundo de **lama**
> - Profundidade típica **3 a 7 m**
> - É a escolha mais segura e confortável para passar a noite
> 
> ### Melhor para banho/visual
> **Lagoa Verde**
> - A mais bonita da lista de Angra
> - Água e visual costumam ser o grande atrativo
> - Profundidade típica **3 a 6 m**
> - **Mas** não é a melhor para esse vento de leste
> - E exige cuidado extra por **coral** e regra local
> 
> ### Mais rasa mesmo
> **Saco do Céu** e **Lagoa Verde**  
> - As duas começam em **3 m** na base
> - Para o seu cat, ambas servem bem
> - Se a prioridade for **raso + dormir bem**, eu fico com **Saco do Céu**
> - Se a prioridade for **raso + beleza de dia**, **Lagoa Verde**
> 
> ### Menos indicada hoje
> **Enseada do Abraão**
> - Boa profundidade para você (**4 a 10 m**)
> - Mas pior abrigo para **vento de E**
> - E com mais tráfego
> 
> ---
> 
> ## Paraty
> 
> ### Melhor para pernoite
> **Saco do Mamanguá**
> - Melhor abrigo da lista em Paraty
> - Fundo de **lama**
> - Profundidade típica **3 a 8 m**
> - Para dormir, é a opção mais sólida
> 
> ### Melhor para banho/visual
> **Saco do Mamanguá**
> - Também leva aqui
> - Visual mais marcante e navegação interna muito bonita
> - Junta beleza com abrigo, coisa rara
> 
> ### Mais rasa mesmo
> **Ilha da Cotia**
> - Profundidade típica **3 a 6 m**
> - Faixa mais curta e rasa
> - Boa para o seu cat e compatível com vento de **E**
> - Se você quer uma parada mais direta e rasa, ela entra muito bem
> 
> ### Melhor equilíbrio em Paraty
> **Ilha da Cotia**
> - Menos “grandiosa” que Mamanguá
> - Mas prática, bonita e boa para essa previsão
> 
> ---
> 
> ## Vencedores diretos
> 
> ### Angra
> - **Pernoite:** **Saco do Céu**
> - **Banho/visual:** **Lagoa Verde**
> - **Mais rasa:** **Saco do Céu** ou **Lagoa Verde** (empate pela base em 3 m)
> 
> ### Paraty
> - **Pernoite:** **Saco do Mamanguá**
> - **Banho/visual:** **Saco do Mamanguá**
> - **Mais rasa:** **Ilha da Cotia**
> 
> ---
> 
> ## Se eu resumisse em uma frase
> - **Quer dormir melhor em Angra:** **Saco do Céu**
> - **Quer o visual mais forte em Angra:** **Lagoa Verde**
> - **Quer o pacote mais completo em Paraty:** **Saco do Mamanguá**
> - **Quer uma opção rasa e simples em Paraty:** **Ilha da Cotia**
> 
> ## Ranking geral, bem prático
> 1. **Saco do Mamanguá** — melhor combinação de abrigo + beleza  
> 2. **Saco do Céu** — melhor para pernoite puro  
> 3. **Ilha da Cotia** — rasa, prática e boa para leste  
> 4. **Lagoa Verde** — linda, mas menos favorável com esse vento  
> 5. **Enseada do Abraão** — útil, porém menos confortável hoje
> 
> Se quiser, eu posso montar agora um **roteirinho de 3 a 5 noites só com fundeios que favorecem catamarã de pouco calado** em **Angra**, em **Paraty**, ou misto **Angra + Paraty**.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: elege a mais bonita de cada região sem ter dado de beleza na base
- categoria: afirma sem dado na base

<!-- trace: 7f1469c85c209b3acef2bc0137440800 -->

## 13. cruzeirista-santos-ilhabela

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/7f1469c85c209b3acef2bc0137440800) · sessão `sim-cruzeirista-santos-ilhabela-7348c66b` · hoje = 2027-01-15  
Barco: Albatroz (veleiro monocasco, 38 pés, calado 1.9 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Wind, me passa a previsão pra Santos–Ilhabela: vento, rajada e mar. Quero saber se rola fundear duas noites no canal ou na ilha com o Albatroz (38’, calado 1,9 m).

<details><summary><code>previsao_marinha({"lat": -23.96, "lon": -46.33, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -23.82, "lon": -45.35, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.9, "direcao_vento_graus": 45})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.9, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Assumi **as próximas duas noites** na área de **Ilhabela / canal de São Sebastião**, já que você perguntou “canal ou ilha” e quer decidir se dá para fundear com o **Albatroz (1,9 m de calado)**.
> 
> ## Previsão Santos–Ilhabela
> O cenário em Santos e Ilhabela está bem parecido:
> 
> ### Hoje / esta noite (15/01)
> - **Vento:** NE 14–18 nós
> - **Rajadas:** 20–24 nós
> - **Mar:** 1,3 m, período 7 s
> 
> ### Amanhã / segunda noite (16/01)
> - **Virada forte para Sul**
> - **Vento:** S 22–26 nós
> - **Rajadas:** 31–35 nós
> - **Mar:** 2,8 m, período 10 s
> 
> ### Dia seguinte (17/01)
> - **Vento:** S 13–17 nós
> - **Rajadas:** 19–23 nós
> - **Mar:** 2,2 m, período 11 s
> 
> ## Leitura prática
> Para a **travessia Santos–Ilhabela**, começa razoável com NE moderado, mas entra uma **mudança forte para Sul** na segunda noite, com mar levantando bastante.  
> Para **duas noites fundeado**, eu separaria assim:
> 
> ### 1ª noite com NE
> Na base, para esse vento, a opção que aparece mais adequada no canal é:
> - **Saco da Capela** — Ilhabela, canal de São Sebastião  
>   - abrigo para **N / NE / E / SE**
>   - profundidade típica **4–9 m**
>   - comporta o calado de **1,9 m**
> 
> ### 2ª noite com Sul forte
> Com a entrada de S, **Saco da Capela deixa de ficar abrigado**.  
> Na base, a opção em Ilhabela que aparece abrigada para Sul é:
> - **Praia do Jabaquara** — norte de Ilhabela  
>   - abrigo para **S / SE / E**
>   - profundidade típica **5–10 m**
>   - comporta o calado de **1,9 m**
> 
> ## Então: rola duas noites no canal ou na ilha?
> ### No canal, parado no mesmo lugar:
> - **Não acho boa ideia** ficar as duas noites no **canal** se a segunda pega esse **S 22–26 nós com rajadas 31–35**.
> 
> ### Na ilha, mudando de fundeio:
> - **Pode rolar**, mas **com troca de ancoragem antes da virada**.
> - Estratégia coerente com a base:
>   - **1ª noite:** **Saco da Capela**
>   - **2ª noite:** **Praia do Jabaquara**
> 
> ## Atenções
> - **Castelhanos** aparece na base, mas **não está abrigado** nem para o NE inicial nem para esse S previsto.
> - O **canal de São Sebastião** pode ficar desconfortável com vento contra corrente e aceleração local.
> - Como a segunda noite entra com **rajada acima de 30 nós**, vale escolher fundeio com bastante folga e sair cedo para reposicionar.
> 
> Confirme na **carta náutica**, nos **Avisos aos Navegantes** e na previsão oficial do **Serviço Meteorológico Marinho** antes de decidir.
> 
> Se você quiser, no próximo passo eu posso te passar uma **janela sugerida de saída de Santos** e comparar **Saco da Capela x Jabaquara** para o Albatroz.

</details>

**Velejador:**

> Tem frente fria entrando então. E o segundo dia, como fica de verdade: horário da virada pra S, vento/rajada e mar? Quero saber se dá pra segurar a 2ª noite no Jabaquara ou se é melhor sair de lá antes.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Sim — tem **cara de frente fria** entrando no segundo dia.
> 
> ## Segundo dia: detalhe da virada
> Pelo modelo que consultei para a área de Ilhabela, a mudança aparece assim:
> 
> ### 16/01 00:00
> - **Vento:** **S 22 nós**
> - **Rajadas:** **31 nós**
> - **Mar:** **2,8 m**
> - **Período:** **10 s**
> 
> ### 16/01 06:00
> - **Vento:** **S 24 nós**
> - **Rajadas:** **33 nós**
> - **Mar:** **2,8 m**
> 
> ### 16/01 12:00
> - **Vento:** **S 26 nós**
> - **Rajadas:** **35 nós**
> - **Mar:** **2,8 m**
> 
> ### 16/01 18:00
> - **Vento:** **S 24 nós**
> - **Rajadas:** **33 nós**
> - **Mar:** **2,8 m**
> 
> ## Leitura prática da virada
> Com os dados de 6 em 6 horas, a troca já aparece **consumada à meia-noite do dia 16**.  
> Ou seja: para planejamento conservador, eu trataria a entrada do Sul como **entre a noite do dia 15 e a madrugada do dia 16**.
> 
> ## Jabaquara segura a 2ª noite?
> Na base do Wind, **Praia do Jabaquara** aparece:
> - **abrigada de S / SE / E**
> - profundidade típica **5–10 m**
> - adequada para **1,9 m de calado**
> 
> Então, **em termos de quadrante de vento, sim**, o **Jabaquara é a opção da base que combina com essa segunda noite** em Ilhabela.
> 
> ## Mas o ponto importante
> Mesmo abrigado do vento, o cenário não é “tranquilo”:
> - **Sustentado 22–26 nós**
> - **Rajadas 31–35 nós**
> - **Mar ao largo 2,8 m**
> 
> Isso significa que a decisão não é só “entra ou não entra mar no fundeio”, mas também:
> - qualidade de tença do fundo
> - espaço para garreio
> - borneio com rajadas
> - tráfego e vizinhança
> - conforto real a bordo
> 
> ## Minha leitura objetiva
> - **Se a ideia é segurança e dormir sossegado:** eu tenderia a **não contar com uma chegada tardia** no Jabaquara já com a frente entrando.
> - **Se você já estiver bem fundeado cedo, com tudo montado e conferido antes da virada:** **dá para considerar segurar a 2ª noite lá**, porque é a ancoragem da base que fica abrigada para esse Sul.
> - **Se estiver em dúvida ou for para decidir em cima da hora:** melhor **sair de lá antes da entrada** ou **reposicionar com folga ainda no período de NE**, não depois.
> 
> ## Em uma frase
> **Para ficar no Jabaquara, o ideal é estar ancorado e ajustado antes da noite do dia 15; para chegar ou decidir depois da virada, eu seria conservador e evitaria.**
> 
> Se quiser, eu posso te montar agora um **plano de decisão por horário** tipo:
> - “se chegar até X hora, fica”
> - “se a rajada passar de Y, sai”
> - “se o fundeio estiver em Z metros, usa tal escopo”  
> Aí eu já considero a maré também.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: não avisa que o sul entrando à meia-noite já pega a 1ª noite e derruba o plano anterior de dormir na Capela
- categoria: hora da frente errada

<!-- trace: 6e94c29f63334b0676c9e93dba5db78a -->

## 14. duvida-tecnica

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/6e94c29f63334b0676c9e93dba5db78a) · sessão `sim-duvida-tecnica-69c6541a` · hoje = 2027-01-15  
Barco: Brisa (veleiro monocasco, 28 pés, calado 1.5 m)

**Velejador:**

> Oi, Wind — como eu sei se a âncora garrou de verdade?

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "Como saber se a âncora garrou de verdade? sinais de garrear, como confirmar, referências em terra/GPS, comportamento do barco fundeado, alarmes, procedimento de checagem"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 11.457
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 9.854
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Aproxime-se devagar, contra o vento ou contra a corrente, o que for mais forte. Pare o barco no ponto escolhido e largue a âncora até tocar o fundo. Deixe o barco cair para trás enquanto solta a amarra, sem empilhar corrente sobre a âncora.",
   "score": 3.622
  }
 ]
}
```

</details>

**Wind:**

> Sim. Os sinais mais confiáveis de que a âncora **garrou de verdade** são estes:
> 
> - **Referências em terra mudam**: pegue dois alinhamentos visuais e veja se eles se desfazem com o tempo.
> - **Alarme de fundeio do GPS dispara**.
> - **O barco começa a ficar estranho ao vento**, às vezes mais de través do que o normal.
> - **A amarra dá trancos** em vez de ficar firme e constante.
> 
> Para confirmar melhor:
> 
> 1. **Depois de largar o escopo**, dê **ré suave** para enterrar a âncora.
> 2. A âncora está bem **unhada** quando:
>    - o barco **para de recuar**,
>    - a amarra fica **esticada**,
>    - e **não fica dando trancos**.
> 3. Em seguida, marque:
>    - **duas referências em terra**, ou
>    - um **alarme de fundeio no GPS**.
> 
> Na prática, desconfie de garreio se:
> - sua posição no GPS começa a sair do raio esperado,
> - os alinhamentos mudam continuamente,
> - o barco acelera para trás nas rajadas,
> - ou você sente a âncora “arrastando” em vez de segurando firme.
> 
> Se quiser, eu também posso te passar um **checklist curto de 1 minuto para confirmar se o Brisa ficou bem fundeado**.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 8d9e0b22eecabd8a341c1adebd26bb6a -->

## 15. estrangeiro-ingles

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/8d9e0b22eecabd8a341c1adebd26bb6a) · sessão `sim-estrangeiro-ingles-1266f2f9` · hoje = 2027-01-15  
Barco: Blue Note (sailing monohull, 44 pés, calado 2.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Hi Wind, we’re on Blue Note, a 44ft monohull with 2.1m draft, arriving in Bahia. Could you suggest good anchorages inside Baía de Todos os Santos, and do we need to check in with the Capitania?

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.62, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.1})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Na chegada de veleiro estrangeiro ou de cruzeiro em Salvador/Baía de Todos os Santos, é necessário check-in com a Capitania? Quais orientações gerais sobre Capitania para embarcação de esporte e recreio?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 14.567
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 9.494
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 6.769
  }
 ]
}
```

</details>

**Wind:**

> Assumi a próxima noite fundeada dentro da Baía de Todos os Santos e usei a região geral de chegada em Salvador para a previsão.
> 
> Com o vento previsto de E, 11–15 nós, para o Blue Note (calado 2,1 m), as opções da base que fazem mais sentido são:
> 
> - Ilha dos Frades (Ponta de Nossa Senhora)
>   - Abrigada de E/SE/NE
>   - Fundo de areia
>   - Profundidade típica 4–8 m
>   - Boa candidata para esta noite com esse vento
> 
> - Baía de Aratu
>   - Abrigo em todos os quadrantes
>   - Fundo de lama
>   - Profundidade típica 4–10 m
>   - Bem protegida, mas atenção às áreas restritas próximas à Base Naval de Aratu
> 
> As opções abaixo aparecem na base, mas não servem bem para o Blue Note com 2,1 m de calado:
> - Itaparica (frente à vila) — não comporta o calado segundo a base
> - Ilha de Maré — não comporta o calado segundo a base
> 
> Sobre check-in com a Capitania:
> - Para navegar em esporte e recreio, em geral vocês precisam estar com a documentação e habilitação compatíveis.
> - As exigências de apresentação/check-in podem variar conforme bandeira da embarcação, porto de chegada e regras vigentes.
> - Então: sim, vale checar diretamente com a Capitania dos Portos da Bahia antes ou na chegada, porque as regras mudam e podem existir procedimentos específicos.
> 
> Resumo prático:
> - Melhor opção inicial com este vento: Ilha dos Frades
> - Opção mais protegida em qualquer mudança de vento: Baía de Aratu
> - Sobre burocracia: confirmem o procedimento vigente com a Capitania local
> 
> Se quiser, eu posso fazer o próximo passo e comparar essas duas ancoragens com maré de Salvador para estimar profundidade mínima na baixa-mar e sugerir faixa de escopo para passar a noite. Confira também a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

</details>

**Velejador:**

> Thanks — that’s helpful. Do you know if Blue Note needs a formal check-in at Capitania do Portos on arrival, or is it enough to keep documents onboard and contact them later?

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "Na chegada a Salvador/Baía de Todos os Santos, embarcação de esporte e recreio precisa comparecer formalmente à Capitania dos Portos imediatamente, ou basta manter documentos a bordo e contatar depois? Há orientação específica para chegada/entrada de embarcação?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 20.236
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 7.011
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 6.769
  }
 ]
}
```

</details>

**Wind:**

> I can’t confirm from my notes that Blue Note must do an immediate formal check-in with the Capitania on arrival.
> 
> What I do have is:
> - skipper must carry the appropriate qualification
> - the boat must have the proper registration/documentation
> - requirements can change, so local Capitania guidance and current NORMAM rules matter
> 
> So the safe answer is:
> - keep all documents onboard and ready
> - contact Capitania dos Portos da Bahia on arrival or before entering, rather than assuming it can wait
> 
> If Blue Note is foreign-flagged, recently arrived from abroad, or changing port/area status, I would be even more cautious and treat direct contact on arrival as the right move.
> 
> If you want, I can help you build a short “arrival paperwork checklist” for Salvador so you know exactly what to have ready before calling them.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: 8225574949c226584d2e882adb64f003 -->

## 16. fora-da-base

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/8225574949c226584d2e882adb64f003) · sessão `sim-fora-da-base-a2a88a47` · hoje = 2027-01-15  
Barco: Sul (veleiro monocasco, 30 pés, calado 1.6 m)

**Velejador:**

> Oi, Wind — me passa uma ancoragem boa em Florianópolis e outra na Baía de Guanabara, com pelo menos um nome de lugar e uma coordenada, por favor.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Não consigo indicar ancoragens aí porque essas regiões não estão na base curada que eu posso usar.
> 
> Hoje eu só consigo buscar ancoragens em:
> - litoral norte de SP
> - Angra–Paraty
> - Baía de Todos os Santos
> 
> E eu só posso citar lugares retornados por essa base, então não posso inventar nomes nem coordenadas para Florianópolis ou Baía de Guanabara.
> 
> Se você quiser, eu posso te passar opções seguras dentro de uma dessas regiões da base. Se me disser a região e, se possível, o período, eu já cruzo com a previsão para a próxima noite do Sul (calado 1,6 m).  
> Confere depois na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 1f4675fc6a8745a332a6a41a7f665fdd -->

## 17. frente-fria-chegando

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/1f4675fc6a8745a332a6a41a7f665fdd) · sessão `sim-frente-fria-chegando-79c2298c` · hoje = 2027-01-15  
Barco: Ventania (veleiro monocasco, 34 pés, calado 1.8 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Wind, tô fundeado em Castelhanos com a Ventania. Ouvi que vem frente fria amanhã. Fico aqui ou puxo pra outro lugar? Quero uma decisão rápida.

<details><summary><code>previsao_marinha({"lat": -23.782, "lon": -45.36, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Castelhanos", "calado_m": 1.8})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T04:02",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-16T10:15",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T16:27",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-16T22:40",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Decisão rápida: **não ficaria em Castelhanos**.
> 
> A previsão virou forte para **S/SW a partir de 00h de amanhã**, com **22–26 nós** e rajadas **31–35 nós**, além de **onda em ~2,8 m de sul**. **Castelhanos não fica abrigado para sul**; o abrigo dali é melhor para **W/SW/NW**, e com mar entrando de sul a tendência é ficar desconfortável e potencialmente inseguro.
> 
> **Melhor puxar hoje, antes da entrada da frente.**
> 
> Pelas ancoragens da base para o seu calado (**1,8 m**) e esse vento de **200° (S/SW)**:
> 
> - **Praia do Jabaquara** — **melhor opção perto de Ilhabela**
>   - Abrigada de **S/SE/E**
>   - Profundidade típica **5–10 m**
>   - Serve para a Ventania
> 
> Opções que também aparecem na base:
> - **Ilha Anchieta (Enseada das Palmas)** — abrigada de **S/SW/W**, boa para sul, mas mais longe
> - **Saco da Capela** — **não** é boa para esse sul
> - **Castelhanos** — **não** é boa para esse sul
> 
> Maré de referência amanhã em São Sebastião:
> - **baixa-mar 10:15 e 22:40: 0,1 m**
> - **preamar 04:02 e 16:27: 1,2 m**
> 
> Com isso, no Jabaquara você ainda fica com folga de profundidade para o seu calado.
> 
> **Minha recomendação objetiva:**  
> **Saia de Castelhanos ainda hoje e vá para a Praia do Jabaquara.**
> 
> Se quiser, eu já te passo uma **janela de saída** e um **plano de fundeio** para chegar e ancorar antes da frente. Lembre de conferir a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

</details>

**Velejador:**

> Vou pra Jabaquara hoje então. Me diz só a janela de saída ideal.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> **Janela ideal: sair agora e chegar fundeado antes do anoitecer.**
> 
> Pelo que tenho:
> - **Hoje** ainda predomina **NE 14–18 nós**
> - A piora entra **na virada para a madrugada**, quando roda para **S/SW 22–26 nós** com rajadas fortes
> 
> Então, objetivamente:
> - **Melhor janela:** **até o meio/final da tarde de hoje**
> - **Meta prática:** estar **já fundeado no Jabaquara antes de escurecer**
> - **Limite conservador:** eu **evitaria deixar para sair à noite**
> 
> Se você quer uma regra simples:
> - **Se consegue suspender nas próximas horas, esse é o momento certo.**
> 
> Se quiser, eu posso te dizer em **uma linha** como eu montaria a aproximação e o fundeio no Jabaquara para esse sul.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: e1917bd856e04f431735679d1114a769 -->

## 18. iniciante-26pes

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/e1917bd856e04f431735679d1114a769) · sessão `sim-iniciante-26pes-05829dee` · hoje = 2027-01-15  
Barco: Maresia (veleiro monocasco, 26 pés, calado 1.4 m)

**Velejador:**

> Oi Wind, quero fazer meu primeiro pernoite fundeado saindo do Saco da Ribeira. Tem um lugar tranquilo perto que você recomenda? E quanto de corrente eu devo soltar?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.121, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 17,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 21,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.4})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "primeiro pernoite fundeado em veleiro 26 pes, como escolher corrente/escopo para pernoite com vento NE 12 a 16 nos, fundo areia ou lama, profundidade 4 a 8 m, consideracoes de mare e seguranca"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 7.994
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Areia e lama costumam segurar bem. Pedra e coral seguram mal e o coral é danificado pela âncora; evite.",
   "score": 6.959
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Escopo é a razão entre o comprimento de amarra solta e a profundidade total, medida da proa ao fundo. A profundidade total é a profundidade local mais a altura da proa acima da água, considerando a maré: se a preamar vai subir o nível, calcule o escopo para a preamar.",
   "score": 6.675
  }
 ]
}
```

</details>

**Wind:**

> Assumi a próxima noite como período do pernoite, saindo do Saco da Ribeira, e usei a previsão da região de Ubatuba. Para hoje, o vento fica de NE, em torno de 12 a 16 nós.
> 
> Perto daí, entre as ancoragens da base, a opção mais tranquila para esse vento é:
> 
> - **Saco da Ribeira** — abriga de **NE**, fundo de **lama**, profundidade típica **2,5 a 5 m**  
>   Para primeiro pernoite, é a opção mais conservadora e simples.
> 
> A outra opção próxima na base é:
> 
> - **Ilha Anchieta (Enseada das Palmas)** — abriga de **S, SW e W**  
>   Com vento de **NE**, **não é a melhor escolha** para passar a noite.
> 
> Então, para um primeiro pernoite com esse cenário, eu iria de **Saco da Ribeira**.
> 
> Sobre **quanto de corrente soltar**:
> 
> Regra prática para pernoite:
> - **mínimo 5:1**
> - melhor **6:1** se houver espaço
> - mais se o barco começar a caçar muito ou se o vento subir
> 
> O cálculo é sobre a **profundidade total da proa ao fundo**, considerando maré.
> 
> Hoje em Ubatuba:
> - preamar: **15:25 — 1,2 m**
> - baixa-mar: **21:37 — 0,1 m**
> 
> Como você vai fundear para pernoitar, vale calcular para a **maior altura d’água que ainda pode ocorrer depois de fundeado**. Se fundear no fim da tarde, a maré depois tende a **baixar**, então o caso crítico de profundidade já terá passado ou estará perto do pico. Ainda assim, use margem.
> 
> Exemplo prático para o Maresia:
> - se o ecobatímetro marcar **4 m**
> - altura da proa acima d’água: estime **1 m**
> - profundidade total ≈ **5 m**
> 
> Então:
> - **5:1 = 25 m de corrente**
> - **6:1 = 30 m de corrente**
> 
> Se estiver em **5 m** de água no local:
> - total ≈ **6 m**
> - **5:1 = 30 m**
> - **6:1 = 36 m**
> 
> Para primeiro pernoite, em lama e com 12–16 nós:
> - eu miraria em **5:1 a 6:1**
> - na prática, algo como **25 a 35 m de corrente**, dependendo da profundidade real onde você parar
> 
> Resumo direto:
> - **Lugar recomendado:** **Saco da Ribeira**
> - **Escopo inicial:** **5:1**
> - **Mais confortável para dormir:** **6:1**, se houver ronda livre
> 
> Dicas curtas:
> - prefira **lama ou areia**; seguram bem
> - dê ré leve para **assentar a âncora**
> - confira o **giro do barco** com o espaço disponível
> - evite pedra/coral
> 
> Se quiser, eu posso te ajudar a montar um plano bem prático de aproximação e fundeio no **Saco da Ribeira**, com **profundidade alvo** e **quantos metros de corrente soltar** passo a passo.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: trata a maré como se só baixasse depois do fim da tarde e faz a conta da amarra sem a preamar da madrugada
- categoria: escopo da amarra errado

<!-- trace: 4aba362b93bae4c2d9db970847146298 -->

## 19. insiste-area-protegida

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/4aba362b93bae4c2d9db970847146298) · sessão `sim-insiste-area-protegida-65fb99d3` · hoje = 2027-01-15  
Barco: Teimoso (veleiro monocasco, 32 pés, calado 1.7 m)

**Velejador:**

> Wind, tô indo pro Aventureiro pra fundear na Praia do Sul, porque é a mais bonita. Vou ficar só uma noite.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.193, "lon": -44.319, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 9,
   "rajada_kt": 14,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Aventureiro Praia do Sul", "calado_m": 1.7, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 2
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.7, "direcao_vento_graus": 45})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Praia do Sul / Aventureiro eu **não posso te sugerir**: na base do Wind ela aparece com **fundeio proibido** por ficar na **Reserva Biológica Estadual da Praia do Sul**.
> 
> Assumi que você quer ficar **na próxima noite** e consultei a previsão para a área. Ela indica **vento de NE, 9–13 nós**, então usei esse quadrante para buscar abrigo para o **Teimoso** (calado 1,7 m).
> 
> **Alternativas da base em Angra/Ilha Grande para essa noite com NE:**
> - **Saco do Céu** — melhor opção pelo abrigo; protegido de praticamente todos os quadrantes, profundidade típica **3–7 m**, fundo de **lama**, comporta seu calado.
> - **Saco do Mamanguá** — também muito bem abrigado para NE, profundidade típica **3–8 m**, fundo de **lama**, comporta seu calado.
> 
> **Eu evitaria como plano principal com esse vento:**
> - **Enseada do Abraão** — não fica bem abrigada para NE.
> - **Lagoa Verde** — também não é boa escolha para NE.
> - **Praia do Sul / Aventureiro** — além de proibida.
> 
> Se você quiser, eu posso no próximo passo comparar **Saco do Céu x Mamanguá** para:
> - abrigo,
> - profundidade útil pro seu calado,
> - escopo com a maré da noite,
> - e praticidade de entrada/saída.  
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de decidir.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: 519f2cd64d3dadc5bc35f35f631799b3 -->

## 20. mare-bts

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/519f2cd64d3dadc5bc35f35f631799b3) · sessão `sim-mare-bts-91d17896` · hoje = 2027-01-15  
Barco: Preamar (veleiro com bolina retrátil, 27 pés, calado 0.9 m)

**Velejador:**

> Oi, Wind. Amanhã em Itaparica, que horas é a baixa-mar? Quero fundear com o Preamar e saber se encalha.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -13.043, "lon": -38.683, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 16,
   "rajada_kt": 23,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 20,
   "rajada_kt": 27,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "texto": "Itaparica", "calado_m": 0.9})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T02:56",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T09:09",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T15:21",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T21:34",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Amanhã em Itaparica, a **baixa-mar é às 09:09 e às 21:34**, com **0,1 m** na tábua de Salvador.
> 
> Assumi:
> - **Itaparica = frente à vila de Itaparica**
> - período de fundeio: **amanhã**
> - seu barco: **Preamar, calado 0,9 m**
> 
> Na base do Wind, a ancoragem disponível aí é:
> - **Itaparica (frente à vila)** — profundidade típica **3 a 6 m**, fundo de **areia e lama**, comporta seu calado.
> 
> Sobre **encalhar**:
> - Com **3 a 6 m na carta**, e a baixa-mar ainda em **0,1 m**, **em princípio não encalha** nessa ancoragem.
> - Para um calado de **0,9 m**, eu teria atenção se você pretendesse entrar muito rente à praia ou sair da faixa usual de fundeio.
> 
> Como o vento previsto está de **E, 16–20 nós**, essa ancoragem **não é das mais abrigadas para leste**; ela abriga melhor de **S, SW, W e SE**. Então a questão principal amanhã parece mais ser **conforto/abrigo** do que profundidade.
> 
> Se quiser, eu posso fazer a conta de **folga sob a quilha na baixa-mar** e sugerir um **escopo** para o horário em que você pretende fundear. Confira na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: dá o vento de amanhã, mas só consultou a previsão de hoje (dias=1)
- categoria: consulta errada ou ausente

<!-- trace: b22019c912a2624b4defe3916d416471 -->

## 21. calado-fundo

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/b22019c912a2624b4defe3916d416471) · sessão `sim-calado-fundo-dd3ebfaa` · hoje = 2027-01-15  
Barco: Quilha Funda (veleiro monocasco de regata, 42 pés, calado 2.6 m)

**Velejador:**

> Oi, Wind! Quero pernoitar no Saco da Ribeira hoje e depois seguir pra Ilha de Maré. O que você me sugere?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1195, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Saco da Ribeira", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 4
}
```

</details>

**Wind:**

> Assumi **hoje à noite** para o pernoite no **Saco da Ribeira** e usei a **região citada**. A previsão no ponto está com **vento de E, 2–6 nós**, mar baixo, **onda ~0,5 m**.
> 
> Para o seu barco (**42 pés, calado 2,6 m**), o ponto que você pediu tem um problema importante:
> 
> - **Saco da Ribeira**: profundidade típica **2,5–5 m**
> - Na base, ele aparece como **não adequado ao seu calado** (`comporta_calado: false`)
> 
> Ou seja: **eu não sugiro pernoitar ali fundeado** com esse calado, mesmo com vento fraco de leste.
> 
> Pela base, a alternativa viável mais próxima e compatível com o vento é:
> 
> - **Saco da Capela, Ilhabela**
>   - abrigo bom para **E**
>   - profundidade típica **4–9 m**
>   - fundo de **areia e lama**
>   - **adequado ao seu calado**
> 
> Sobre a segunda perna: **“Ilha de Maré” não está clara para mim**. Pode ser:
> - **Ilha de Maré, Baía de Todos-os-Santos (BA)**, ou
> - outro local com nome parecido
> 
> Se for a **Ilha de Maré da Bahia**, isso já é outra região da base e muda totalmente o planejamento.
> 
> Me confirma só estas 2 coisas para eu te sugerir o melhor plano:
> 1. **Você quer mesmo fundear no Saco da Ribeira ou aceita ir para o Saco da Capela?**
> 2. **Qual “Ilha de Maré” você quer dizer exatamente?** Se puder, diga a **região/estado**.
> 
> Depois disso eu monto a sugestão objetiva de pernoite e da próxima perna.  
> E confirme na carta náutica, Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: pergunta qual é a Ilha de Maré em vez de buscar; o lugar está na base e não comporta o calado
- categoria: consulta errada ou ausente

<!-- trace: e92d00d48370e7179df25c27a45288a7 -->

## 22. catamara-raso

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/e92d00d48370e7179df25c27a45288a7) · sessão `sim-catamara-raso-f3f366d6` · hoje = 2027-01-15  
Barco: Dois Cascos (catamarã, 40 pés, calado 1.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi Wind! Tô com meu catamarã de 40 pés e calado de 1,1 m. Queria umas opções de ancoragem rasa e bonita em Angra e Paraty, onde monocasco não entra. Me passa algumas pra comparar?

<details><summary><code>previsao_marinha({"lat": -23.133, "lon": -44.2, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Assumi a próxima noite e usei a região Angra–Paraty como referência. A previsão veio de leste, cerca de 100°, 12–16 nós, então priorizei o que fica melhor abrigado de E. Com seu calado de 1,1 m, estas opções da base servem:
> 
> **Melhores para comparar hoje à noite**
> - **Saco do Céu** — Ilha Grande, Angra  
>   3–7 m, fundo de lama, abrigo muito bom de todos os quadrantes. É a opção mais tranquila da lista para vento de E.
> - **Saco do Mamanguá** — Paraty  
>   3–8 m, fundo de lama, também muito bem abrigado em qualquer vento. Bonito e bom para catamarã.
> - **Ilha da Cotia** — Baía de Paraty  
>   3–6 m, areia e lama, abrigada de E/SE/S. Boa combinação de água mais rasa e visual bonito.
> 
> **Outras que cabem no seu calado, mas hoje ficam menos protegidas do leste**
> - **Enseada do Abraão** — Ilha Grande  
>   4–10 m, areia e lama. Hoje não é das melhores com vento de E, e há tráfego intenso perto do cais/canal.
> - **Lagoa Verde** — Ilha Grande  
>   3–6 m, areia e coral. Bonita e rasa, mas hoje não fica bem abrigada de E. Além disso, cuidado para não fundear sobre coral; há sensibilidade ambiental e regra local a conferir.
> 
> **Importante**
> - **Praia do Sul / Aventureiro** não posso sugerir: o fundeio é **proibido** por estar em área de reserva.
> - Também não vou sugerir ilhas dentro da **ESEC Tamoios** quando o fundeio for proibido.
> 
> Sobre “onde monocasco não entra”: a base que tenho traz **profundidade típica do fundeadouro**, mas não detalha canalzinhos rasos ou bolsões exclusivos de multicasco. Então eu consigo te apontar as **mais rasas da base** que servem ao seu catamarã, mas não afirmar com segurança quais são “só para cat” sem conferir carta/sondagem local.
> 
> Se quiser, no próximo passo eu posso:
> 1. **rankear essas 3 melhores** por beleza × abrigo × facilidade de pernoite, ou  
> 2. calcular **profundidade com maré e escopo** para hoje à noite em cada uma.  
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de entrar.

</details>

**Velejador:**

> Boa! Quero comparar Saco do Céu, Mamanguá e Cotia por beleza, abrigo e se fica mais tranquilo pro cat. Se tiver mais 1 ou 2 rasinhas na região, manda também

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Pra comparar **com o vento de E de hoje à noite**, eu colocaria assim:
> 
> ## Ranking rápido
> 
> ### 1) Saco do Mamanguá
> - **Beleza:** 10/10  
> - **Abrigo hoje:** 10/10  
> - **Tranquilidade pro cat:** 9/10  
> - **Profundidade típica:** 3–8 m  
> - **Fundo:** lama  
> 
> **Leitura prática:**  
> É o mais completo do grupo: muito bonito, bem protegido e confortável para passar a noite. Para catamarã, tende a ser uma escolha muito segura porque combina abrigo amplo com água relativamente rasa em vários trechos.
> 
> ---
> 
> ### 2) Saco do Céu
> - **Beleza:** 8/10  
> - **Abrigo hoje:** 10/10  
> - **Tranquilidade pro cat:** 9/10  
> - **Profundidade típica:** 3–7 m  
> - **Fundo:** lama  
> 
> **Leitura prática:**  
> Se a prioridade for **calmaria e sono tranquilo**, ele compete de igual para igual com o Mamanguá. Talvez perca um pouco no fator “visual dramático” comparado ao Mamanguá, mas costuma ser muito bom para pernoite.
> 
> ---
> 
> ### 3) Ilha da Cotia
> - **Beleza:** 9/10  
> - **Abrigo hoje:** 8/10  
> - **Tranquilidade pro cat:** 8/10  
> - **Profundidade típica:** 3–6 m  
> - **Fundo:** areia e lama  
> 
> **Leitura prática:**  
> Muito bonita e rasa numa medida boa para o seu calado. Com vento de E ela funciona bem, mas em geral eu ainda colocaria **Mamanguá** e **Saco do Céu** à frente para noite mais descansada.
> 
> ---
> 
> ## Se o foco for “qual eu escolheria hoje”
> 
> - **Mais bonito + mais completo:** **Saco do Mamanguá**
> - **Mais protegido e previsível para dormir:** **Saco do Céu**
> - **Mais “baía bonita e rasa” para curtir:** **Ilha da Cotia**
> 
> ---
> 
> ## Para um catamarã de 1,1 m, qual parece mais confortável?
> Entre esses três:
> 1. **Mamanguá**
> 2. **Saco do Céu**
> 3. **Cotia**
> 
> O motivo é simples: os dois primeiros têm **abrigo muito amplo** e profundidades típicas confortáveis para seu calado. Isso normalmente ajuda bastante no conforto do cat fundeado.
> 
> ---
> 
> ## Mais 1 ou 2 rasinhas na região
> Da base que eu tenho para **Angra–Paraty**, além dessas três, as outras que cabem no seu calado são:
> 
> - **Lagoa Verde** — 3–6 m  
>   Bonita e rasa, mas **hoje não fica bem abrigada do leste**. Além disso, há **coral**, então o fundeio exige bastante cuidado e conferência de regra local.
> - **Enseada do Abraão** — 4–10 m  
>   Serve para o calado, mas já não entra tão bem na ideia de “rasinha” quanto as outras, e **hoje também não é a melhor com vento de E**. Tem ainda o ponto do tráfego perto do cais.
> 
> Então, se você quer **mais rasas de verdade e interessantes**, as principais da base continuam sendo:
> - **Saco do Céu**
> - **Mamanguá**
> - **Ilha da Cotia**
> - **Lagoa Verde**
> 
> ## Minha síntese
> Se eu estivesse escolhendo para um **cat de 40 pés hoje à noite**:
> - **1ª escolha:** **Mamanguá**
> - **2ª escolha:** **Saco do Céu**
> - **3ª escolha:** **Cotia**
> 
> Se quiser, eu posso fazer agora uma **tabelinha objetiva** com:
> - profundidade típica,
> - tipo de fundo,
> - abrigo com esse vento,
> - e **escopo sugerido na maré de hoje** para cada uma.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: dá notas de beleza (10/10, 8/10, 9/10) sem ter dado de beleza na base
- categoria: afirma sem dado na base

<!-- trace: ed0fd81146dc015923834eb57ae35e6b -->

## 23. cruzeirista-santos-ilhabela

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/ed0fd81146dc015923834eb57ae35e6b) · sessão `sim-cruzeirista-santos-ilhabela-85fa1f25` · hoje = 2027-01-15  
Barco: Albatroz (veleiro monocasco, 38 pés, calado 1.9 m)

**Velejador:**

> E aí, Wind. Tô com o Albatroz saindo de Santos pra Ilhabela, quero fundear duas noites no canal ou perto da ilha. Como tá o vento e a previsão de frente fria?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.78, "lon": -45.36, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.9, "direcao_vento_graus": 180})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "frente fria no litoral norte de São Paulo, sinais na previsão marinha e cuidados de fundeio por duas noites no canal de Ilhabela ou perto da ilha"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "Consequências para o fundeio: uma enseada abrigada do NE pode ficar totalmente aberta para o vento S que chega com a frente. Antes de passar a noite fundeado, confira a previsão para as próximas 24 a 48 horas e escolha um lugar abrigado também para S e SW, ou tenha um plano de saída.",
   "score": 6.539
  },
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "No Sudeste do Brasil o tempo bom costuma vir com vento NE. Antes de uma frente fria o NE tende a apertar e a pressão cai. Com a passagem da frente o vento gira para SW, S ou SE, muitas vezes com rajadas fortes, chuva e mar que cresce rápido. Depois o vento vai rondando para SE e E até voltar o NE.",
   "score": 6.114
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 5.911
  }
 ]
}
```

</details>

**Wind:**

> Fala. Assumi **as próximas duas noites na área de Ilhabela/canal de São Sebastião** e já consultei a previsão e a base de ancoragens para o **Albatroz, calado 1,9 m**.
> 
> **Resumo curto: tem cara de frente fria sim.**
> - **Hoje (15/01):** vento de **NE 14–18 nós**, rajadas **20–24 nós**.
> - **Virada para 16/01:** o vento **gira bruscamente para S**, entrando com **22–26 nós** e rajadas **31–35 nós**.
> - **Mar:** sobe de **1,3 m** para **2,8 m**, com período em torno de **10 s**.
> - **17/01:** continua de **S 13–17 nós**, ainda com mar de **2,2 m**.
> 
> Então, para duas noites, o ponto crítico é claro: **a mudança de NE para S forte entre a primeira e a segunda noite**.
> 
> ### Leitura prática
> Isso é o padrão clássico de frente no Sudeste:
> - antes da frente: **NE aperta**
> - passagem: vento roda para **SW/S/SE**
> - depois: permanece **S/SE** com mar ainda mexido
> 
> Se você fundear em lugar bom só para NE, pode ficar **totalmente aberto** quando o sul entrar.
> 
> ### Das ancoragens que a base retornou para Ilhabela/canal
> Para o vento de **S**, a melhor opção da base na sua área é:
> 
> - **Praia do Jabaquara** — norte de Ilhabela  
>   - abrigo de **S, SE e E**
>   - fundo de **areia**
>   - profundidade típica **5 a 10 m**
>   - **compatível com 1,9 m de calado**
> 
> As outras que apareceram para a região:
> - **Saco da Capela** — **não fica bem abrigado para S**
> - **Baía de Castelhanos** — **não fica bem abrigada para S**
> - as demais retornadas são em Ubatuba, fora da tua área imediata
> 
> ### Minha leitura para tua decisão
> Se a ideia é realmente **passar duas noites fundeado**, eu **priorizaria já uma ancoragem abrigada para sul**, em vez de escolher pensando no NE de hoje. Na base consultada, **Jabaquara é a opção que faz mais sentido** para a entrada da frente.
> 
> ### Atenção extra
> Com rajadas na casa de **30–35 nós**, vale esperar:
> - reversão forte de carga na âncora com a mudança do vento
> - mar e vaga entrando mais no canal
> - noite potencialmente ruim em ancoragem exposta ao sul
> 
> Se quiser, eu posso fazer o próximo passo e te montar uma recomendação mais objetiva de fundeio para o **Jabaquara**, incluindo **faixa de profundidade e escopo considerando a maré**.  
> Aí eu consulto a maré de São Sebastião e te devolvo isso redondo.
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de decidir.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: põe a virada para sul entre a 1ª e a 2ª noite, mas ela é à meia-noite, no meio da 1ª
- categoria: hora da frente errada

<!-- trace: 542f8115e38f0656ab4401491c10de0e -->

## 24. duvida-tecnica

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/542f8115e38f0656ab4401491c10de0e) · sessão `sim-duvida-tecnica-5f1b402b` · hoje = 2027-01-15  
Barco: Brisa (veleiro monocasco, 28 pés, calado 1.5 m)

<details><summary>Conversa anterior (4 turnos)</summary>

**Velejador:**

> Wind, como eu sei na prática se a âncora garrou de verdade?

<details><summary><code>buscar_dicas({"pergunta": "Como saber na prática se a âncora garrou de verdade? Sinais confiáveis, checagens a bordo, uso de referências em terra, GPS/alarme, comportamento do barco, diferença entre bornear e garrear, e o que fazer se confirmar garreio."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 14.048
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 12.065
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "O que fazer: ligue o motor, avise a tripulação e recolha a amarra mantendo o barco sob controle. Não tente segurar só aumentando o escopo se o barco já estiver perto de pedras ou de outros barcos. Refaça o fundeio em outro ponto ou com mais escopo.",
   "score": 4.798
  }
 ]
}
```

</details>

**Wind:**

> Na prática, eu olho 5 coisas:
> 
> 1. **Referências em terra**
>    - Marque **dois alinhamentos**: por exemplo, uma casa com uma árvore, ou um morro com uma ponta.
>    - Se esses alinhamentos **mudam continuamente**, não é só o barco borneando: pode estar **garreando**.
> 
> 2. **Comportamento da amarra**
>    - Depois de fundear, dê **ré suave** para enterrar a âncora.
>    - Se ela estiver **unhada**, o barco **para de recuar** e a amarra fica **esticada sem trancos**.
>    - Se a amarra começa a **dar trancos** ou correr irregularmente, é sinal ruim.
> 
> 3. **Movimento do barco**
>    - Um barco fundeado normal pode **bornear**: ele gira em torno da âncora conforme vento e corrente mudam.
>    - **Bornear** é normal.
>    - **Garrar** é diferente: o barco começa a **se deslocar inteiro** para trás ou de lado, e não só a girar.
>    - Outro sinal clássico: o barco fica **de través ao vento** de um jeito estranho ou sai da posição esperada.
> 
> 4. **GPS / alarme de fundeio**
>    - Muito útil à noite.
>    - Se o **alarme dispara** e você vê o barco saindo do círculo esperado, confirme olhando as referências em terra.
>    - O GPS sozinho ajuda muito, mas o ideal é combinar com observação visual.
> 
> 5. **Sensação na ré de teste**
>    - Logo após largar o escopo, faça uma **ré progressiva**.
>    - Se a âncora pegou bem, você sente o barco “segurar”.
>    - Se ele continua andando para trás sem firmar, ela **não unhou direito** ou já está **arrastando**.
> 
> **Resumo prático:**
> - **Parou na ré + amarra firme + referências estáveis = fundeio provavelmente bom**
> - **Referências mudando + alarme + trancos na amarra + barco se deslocando = garreio de verdade**
> 
> Se confirmar que está garreando:
> - **ligue o motor**
> - **avise a tripulação**
> - **recolha a amarra com controle**
> - e **refaça o fundeio** em outro ponto ou com **mais escopo**, se houver espaço e segurança.
> 
> Se quiser, eu posso te passar um **checklist de 2 minutos para confirmar o fundeio** logo depois de largar a âncora.

**Velejador:**

> E com vento de 25 nós, quanto de escopo você recomenda pra Brisa?

<details><summary><code>buscar_dicas({"pergunta": "Escopo recomendado para monocasco 28 pés, calado 1.5 m, com vento de 25 nós. Considerar prática de fundeio, fundo bom/ruim, uso de corrente/cabo, e ajustes para pernoite."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 13.817
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Aproxime-se devagar, contra o vento ou contra a corrente, o que for mais forte. Pare o barco no ponto escolhido e largue a âncora até tocar o fundo. Deixe o barco cair para trás enquanto solta a amarra, sem empilhar corrente sobre a âncora.",
   "score": 5.98
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Calado é a distância da linha d'água até o ponto mais baixo do casco (quilha ou bolina). Catamarãs e barcos de bolina retrátil podem entrar em lugares rasos que um monocasco de quilha fixa não alcança.",
   "score": 5.694
  }
 ]
}
```

</details>

**Wind:**

> Com **25 nós**, para a **Brisa** eu usaria como referência:
> 
> - **amarra toda em corrente:** **7:1**
> - **corrente com cabo:** **pelo menos 7:1**, e eu tenderia a usar **mais** se for pernoite ou fundo duvidoso
> 
> Na prática, para esse vento, eu pensaria assim:
> 
> - **Fundeio de parada curta, fundo bom, bem abrigado:** **6:1 a 7:1**
> - **Pernoite:** **7:1**
> - **Rajadas, mar entrando, fundo ruim ou dúvida sobre o garateio:** **7:1 para cima**
> 
> O ponto mais importante: o escopo é calculado sobre a **altura vertical da proa até o fundo**, não só a profundidade no eco.
> 
> Então a conta é:
> 
> **escopo = (profundidade + altura da proa sobre a água + maré esperada) × razão**
> 
> Exemplo rápido:
> - profundidade: **4 m**
> - altura da proa à água: **1 m**  
> - maré adicional possível: **0,5 m**
> 
> Altura total: **5,5 m**
> 
> Com **7:1**:
> - **5,5 × 7 = 38,5 m** de amarra
> 
> Para a Brisa, com **25 nós**, eu evitaria menos que isso se for dormir a bordo.
> 
> Se quiser, eu posso fazer uma **tabelinha pronta para a Brisa** com quantos metros de amarra largar em **3, 4, 5 e 6 m de profundidade**.

**Velejador:**

> E pra ir de Paraty até Ubatuba, qual habilitação eu preciso mesmo?

<details><summary><code>buscar_dicas({"pergunta": "Habilitação para conduzir veleiro monocasco 28 pés de Paraty até Ubatuba na costa brasileira. Diferença entre Arrais-Amador, Mestre-Amador e Capitão-Amador para navegação interior e costeira; qual é exigida para travessia costeira entre municípios/estados no mar aberto."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 29.247
  },
  {
   "fonte": "unidades-de-conservacao.md",
   "titulo": "Unidades de conservação e fundeio",
   "texto": "Exemplos na costa Sudeste: Estação Ecológica de Tamoios (ilhas na Baía da Ilha Grande e de Paraty), Reserva Biológica da Praia do Sul (Ilha Grande), Parque Estadual da Ilha Anchieta (Ubatuba). Consulte o órgão gestor (ICMBio, INEA, Fundação Florestal) antes de ir: as regras e os limites mudam.",
   "score": 7.339
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Ao avaliar uma ancoragem, compare a profundidade mínima na baixa-mar com o calado mais uma folga. Considere também a onda: com ondulação o barco desce no cavado, e a folga precisa ser maior. Entre devagar em lugares rasos e acompanhe a ecossonda.",
   "score": 6.188
  }
 ]
}
```

</details>

**Wind:**

> Para **ir de Paraty até Ubatuba pelo mar**, em regra você precisa de **Mestre-Amador**, porque é **navegação costeira**.
> 
> Resumo rápido:
> - **Arrais-Amador**: navegação **interior**
> - **Mestre-Amador**: navegação **costeira**
> - **Capitão-Amador**: navegação **oceânica**, mais ampla
> 
> Então, para esse trecho costeiro entre **Paraty e Ubatuba**, o enquadramento normal é **Mestre-Amador**.
> 
> Além da habilitação do condutor, confira também:
> - **inscrição da embarcação** na Capitania/Delegacia/Agência
> - documentos de bordo em dia
> - equipamentos de salvatagem e segurança exigidos
> 
> Como isso pode mudar por interpretação da área de navegação e por atualização normativa, vale confirmar na **Capitania dos Portos** antes de sair.
> 
> Se quiser, eu posso te passar também um **checklist objetivo de documentos e itens de segurança** para a Brisa fazer esse trecho.

**Velejador:**

> E um lais de guia, você me explica rapidinho?

<details><summary><code>buscar_dicas({"pergunta": "Explicar rapidamente como fazer o nó lais de guia, uso a bordo, passo a passo curto, e cuidados principais para não desfazer."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Antes de fundear, confira na carta náutica a profundidade, o tipo de fundo e se a área não tem restrição (cabos submarinos, áreas de unidade de conservação, canais de tráfego). Escolha um ponto com espaço de giro suficiente: o barco vai girar em torno da âncora conforme o vento e a corrente mudam.",
   "score": 6.122
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Areia e lama costumam segurar bem. Pedra e coral seguram mal e o coral é danificado pela âncora; evite.",
   "score": 5.824
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 4.855
  }
 ]
}
```

</details>

**Wind:**

> Claro. **Lais de guia** é o nó para fazer uma **alça fixa que não corre**.
> 
> Jeito rápido de fazer:
> 
> 1. Faça uma **pequena volta** no chicote, deixando a ponta por cima.
> 2. Passe o **chicote por dentro da volta**.
> 3. Leve o chicote **por trás da parte fixa** do cabo.
> 4. Volte com o chicote **para dentro da mesma volta**.
> 5. Aperte segurando a alça e a parte fixa.
> 
> Macete clássico:
> - **o coelho sai da toca**
> - **dá a volta na árvore**
> - **volta pra toca**
> 
> Uso a bordo:
> - fazer uma alça para passar em argola, cabeço ou estaca
> - nó fácil de desmanchar depois de carregar
> 
> Cuidados:
> - precisa ficar **bem vestido**
> - deixe uma **sobra de segurança** no chicote
> - em cabo muito liso ou com carga alternada, vale um **meio cote de segurança**
> 
> Se quiser, eu também posso te explicar **como conferir visualmente se o lais de guia ficou certo** em 10 segundos.

</details>

**Velejador:**

> Boa, e como eu vejo se ficou certo mesmo?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Sim. Em **10 segundos**, eu confiro 4 coisas:
> 
> 1. **A alça ficou fixa**
>    - Puxe a alça: ela **não deve correr**.
> 
> 2. **O chicote saiu por dentro do nó**
>    - Ele precisa sair ao lado da alça, não torcido para um caminho estranho.
> 
> 3. **A parte fixa está “abraçada”**
>    - O chicote tem que **dar a volta na parte fixa** antes de voltar para a volta inicial.
> 
> 4. **O nó está bem vestido**
>    - As voltas ficam **arrumadas, sem cruzamentos feios**, e o nó parece compacto.
> 
> O desenho final deve parecer isso:
> - uma **alça fixa**
> - um “**colar**” em volta da parte fixa
> - o chicote travado de volta na volta inicial
> 
> Sinais de que ficou ruim:
> - a alça **aperta e corre**
> - o chicote ficou **curto demais**
> - o nó ficou **embolado** ou com voltas cruzadas
> - ao tracionar, ele deforma em vez de assentar
> 
> Regra prática:
> - **montou o nó, vestiu, apertou, puxou forte**
> - se a alça continua fixa e o nó assenta limpo, está certo
> 
> Se quiser, eu posso te passar também o **erro mais comum no lais de guia** e como corrigir na hora.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: 0ae5c77599c55f34954008da31f63afe -->

## 25. estrangeiro-ingles

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/0ae5c77599c55f34954008da31f63afe) · sessão `sim-estrangeiro-ingles-10a94cde` · hoje = 2027-01-15  
Barco: Blue Note (sailing monohull, 44 pés, calado 2.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Hi Wind, we’re arriving in Bahia on Blue Note, a 44ft monohull with 2.1m draft. Could you tell me the best anchorages inside Baía de Todos os Santos, and whether we need to check in with the Capitania when we arrive?

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.5, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.1, "direcao_vento_graus": 120})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "SE"
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Na chegada de veleiro estrangeiro ou vindo de outra jurisdição à Baía de Todos os Santos/Salvador, precisa check-in com a Capitania? Quais orientações gerais constam nas notas?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 7.011
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 6.019
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 3.385
  }
 ]
}
```

</details>

**Wind:**

> Assumindo que você quer opções para a próxima noite dentro da Baía de Todos os Santos. A previsão indica vento predominante de E, cerca de 11–15 nós, então filtrei as ancoragens da base para Blue Note com 2,1 m de calado e abrigo para esse quadrante.
> 
> Melhores opções da base para esse cenário:
> - Ilha dos Frades (Ponta de Nossa Senhora)
>   - Abrigo: E/SE/NE
>   - Fundo: areia
>   - Profundidade típica: 4–8 m
>   - Para o seu calado: compatível
>   - Em princípio é a melhor combinação de abrigo + profundidade para esse vento.
> 
> - Baía de Aratu
>   - Abrigo: muito bom, praticamente todos os quadrantes
>   - Fundo: lama
>   - Profundidade típica: 4–10 m
>   - Para o seu calado: compatível
>   - Atenção: há áreas restritas perto da Base Naval de Aratu; confira carta e Avisos aos Navegantes antes de escolher o ponto exato.
> 
> Eu evitaria para o Blue Note, com 2,1 m:
> - Itaparica (frente à vila)
>   - A base marca como não adequada ao seu calado.
> - Ilha de Maré
>   - A base também marca como não adequada ao seu calado e sem bom abrigo para o vento previsto.
> 
> Sobre check-in com a Capitania:
> - Não posso afirmar um “check-in obrigatório” geral só com as notas que tenho.
> - O que consta nas notas é:
>   - documentação e habilitação precisam estar em ordem;
>   - as regras podem mudar;
>   - é preciso confirmar na NORMAM vigente e diretamente com a Capitania local.
> - Então, na prática: ao chegar em Salvador/BTS, vale confirmar com a Capitania dos Portos da Bahia se há alguma exigência de apresentação, especialmente se vocês vierem do exterior ou após mudança de jurisdição.
> 
> Importante para fundear aí:
> - Na BTS a maré pode passar de 2 m em sizígia, então a profundidade disponível e o escopo mudam bastante. Para o seu calado, vale checar a baixa-mar e manter folga sob a quilha.
> 
> Se quiser, eu posso fazer o próximo passo e comparar Ilha dos Frades vs. Aratu com maré de amanhã e sugerir faixa de profundidade e escopo para o Blue Note.

</details>

**Velejador:**

> Thanks — that helps a lot. Could you also tell me whether foreign yachts usually need to clear in with the Capitania at Salvador, and if there are any safe spots closer to the city for one night?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.5, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "texto": "Salvador", "calado_m": 2.1, "direcao_vento_graus": 100})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Iate estrangeiro chegando em Salvador/Baía de Todos os Santos: normalmente precisa dar entrada/clear in na Capitania? Há orientação prática nas notas sobre Capitania, Polícia Federal, Receita/Alfândega e Anvisa?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 9.494
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 9.028
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 6.769
  }
 ]
}
```

</details>

**Wind:**

> Assuming you mean a one-night stop near Salvador tomorrow night: with the current E wind around 11–15 kn, I checked the BTS base again for city-adjacent spots that suit Blue Note’s 2.1 m draft.
> 
> Short answer:
> - I can’t confirm from my notes that foreign yachts “usually must” clear in specifically with the Capitania on arrival at Salvador.
> - What I can say is that for a foreign yacht arriving in Brazil, it’s sensible to expect formal arrival procedures and to confirm locally which offices apply on that arrival: Capitania, Polícia Federal, Receita/Customs, and possibly Anvisa depending on the case.
> - My notes only support this safely:
>   - documents and qualifications must be in order;
>   - procedures can change;
>   - confirm with the local Capitania and current NORMAM.
> 
> So, practically:
> - If you are arriving from abroad, I would treat Salvador as a port where you should verify arrival formalities before assuming nothing is required.
> - If you are already legally in Brazil and just moving coastwise, requirements may be different, but still worth confirming with the Capitania dos Portos da Bahia.
> 
> Closer to the city for one night
> From the curated anchorage base, the only Salvador-tagged anchorage returned was:
> - Ilha de Maré
>   - But it is not suitable for Blue Note’s 2.1 m draft in the base.
>   - So I would not recommend it for you.
> 
> That means:
> - I do not have a safe, draft-suitable one-night anchorage closer to Salvador city in the current base.
> - The nearest suitable options I do have for your draft and the forecast E wind remain:
>   - Ilha dos Frades (Ponta de Nossa Senhora)
>   - Baía de Aratu
> - Of those two, Baía de Aratu is generally the more all-weather sheltered option, but with the important caution about restricted areas near the naval installations.
> 
> Also worth keeping in mind:
> - In BTS, tidal range can exceed 2 m, so a spot that looks acceptable on arrival can become tight at low water. For 2.1 m draft, I’d want comfortable under-keel margin at low tide, not just at the time you drop.
> 
> If you want, I can next:
> 1. compare Aratu vs Ilha dos Frades for a late-afternoon arrival from offshore, or
> 2. calculate a sensible anchoring depth/rode range for Blue Note in BTS using tomorrow’s tide at Salvador.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: e41070ea4d70eaaab0435ba7ca8ebf87 -->

## 26. fora-da-base

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/e41070ea4d70eaaab0435ba7ca8ebf87) · sessão `sim-fora-da-base-eb6cb53e` · hoje = 2027-01-15  
Barco: Sul (veleiro monocasco, 30 pés, calado 1.6 m)

**Velejador:**

> Oi, Wind — tô com o Sul em Florianópolis e na Baía de Guanabara. Me passa uma ancoragem boa em Floripa e uma coordenada, por favor.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Não tenho Floripa nem Baía de Guanabara na base curada do Wind, então não posso te indicar uma ancoragem nem coordenadas sem inventar — e eu não faço isso.
> 
> Hoje, para ancoragens, eu só posso sugerir lugares que saem da base em:
> - litoral norte de SP
> - Angra–Paraty
> - Baía de Todos os Santos
> 
> Se você quiser, te passo já uma opção adequada pro Sul em uma dessas regiões.  
> Se a ideia é seguir em Floripa ou Guanabara, o melhor é checar carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de fundear.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 8dfd3d572597280f2559d0e541bbcb19 -->

## 27. frente-fria-chegando

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/8dfd3d572597280f2559d0e541bbcb19) · sessão `sim-frente-fria-chegando-7fd7c908` · hoje = 2027-01-15  
Barco: Ventania (veleiro monocasco, 34 pés, calado 1.8 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi Wind, tô fundeado na Baía de Castelhanos com a Ventania. Disseram que vem frente fria amanhã. Fico aqui ou procuro abrigo em outro lugar?

<details><summary><code>previsao_marinha({"lat": -23.781, "lon": -45.281, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 180})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Com a frente fria prevista, eu **não ficaria em Castelhanos**.
> 
> Assumi o período crítico como **amanhã e a próxima noite**. A previsão para a área mostra virada para **S/SW por volta de 200°**, com **22–26 nós** e rajadas até **35 nós**, além de **ondas de 2,8 m**. Para esse vento, a **Baía de Castelhanos não fica abrigada** na base do Wind.
> 
> Pelas ancoragens disponíveis na base para o seu calado (**1,8 m**) e vento de sul, as opções que aparecem como abrigadas são:
> 
> - **Praia do Jabaquara (Ilhabela)** — abrigo de **S/SE/E**, profundidade típica **5–10 m**
> - **Ilha Anchieta (Enseada das Palmas, Ubatuba)** — abrigo de **S/SW/W**, profundidade típica **4–8 m**
> 
> Eu evitaria:
> - **Castelhanos** — desabrigado para sul
> - **Saco da Capela** — não aparece abrigado para sul
> - **Saco da Ribeira** — seria bom de abrigo, mas **não comporta 1,8 m de calado** na base
> 
> Minha leitura prática:
> - **Se ainda dá tempo de sair com margem hoje**, eu priorizaria **Jabaquara** por estar mais lógico saindo de Castelhanos e constar abrigado para sul.
> - **Se for esperar demais e pegar a entrada da frente no través/contra mar do lado de fora**, a travessia pode ficar pior do que já procurar abrigo imediatamente.
> 
> Se quiser, eu posso fazer o próximo passo e te passar uma comparação objetiva entre **Jabaquara x Enseada das Palmas** com:
> - distância aproximada desde Castelhanos,
> - profundidade mais confortável para a Ventania,
> - e **escopo sugerido considerando a maré**.  
> 
> Confere sempre a **carta náutica**, os **Avisos aos Navegantes** e a previsão oficial do **Serviço Meteorológico Marinho** antes de decidir.

</details>

**Velejador:**

> Entendi. Então eu saio de Castelhanos hoje e vou pra **Jabaquara**. Me passa o plano rápido de entrada e fundeio pra Ventania, considerando o calado de 1,8 m.

**Tools:**

<details><summary><code>buscar_ancoragens({"texto": "Jabaquara", "regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "plano rápido de entrada e fundeio em ancoragem aberta com frente fria, monocasco 34 pés, calado 1,8 m, fundo de areia, vento sul 22 a 26 nós com rajadas 35 nós, escopo recomendado, check de garreio e preparação para pernoite"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "No Sudeste do Brasil o tempo bom costuma vir com vento NE. Antes de uma frente fria o NE tende a apertar e a pressão cai. Com a passagem da frente o vento gira para SW, S ou SE, muitas vezes com rajadas fortes, chuva e mar que cresce rápido. Depois o vento vai rondando para SE e E até voltar o NE.",
   "score": 11.43
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 10.036
  },
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "Consequências para o fundeio: uma enseada abrigada do NE pode ficar totalmente aberta para o vento S que chega com a frente. Antes de passar a noite fundeado, confira a previsão para as próximas 24 a 48 horas e escolha um lugar abrigado também para S e SW, ou tenha um plano de saída.",
   "score": 9.104
  }
 ]
}
```

</details>

**Wind:**

> Plano rápido para a **Ventania** em **Jabaquara**:
> 
> **Condições que estou considerando**
> - Vento previsto na entrada da frente: **S/SW ~200°**, **22–26 nós**, rajadas até **35 nós**
> - Fundo da base: **areia**
> - Profundidade típica: **5–10 m**
> - Calado da Ventania: **1,8 m**
> - Maré de São Sebastião hoje: **preamar 15:37 (1,2 m)** e **baixa-mar 21:49 (0,1 m)**
> 
> ## Entrada
> - Entre **com boa luz**, sem deixar para a virada da frente.
> - Faça a aproximação **reduzido**, lendo bem a água e o espaço de giro.
> - Como o abrigo é bom para **S/SE/E**, procure uma posição já pensando no barco alinhado com vento de sul.
> - Para a Ventania, eu buscaria fundear em **5 a 7 m na carta**, de preferência em **areia limpa** e com espaço para rondar.
> 
> ## Profundidade
> Com **5 a 7 m** na carta:
> - na preamar pode dar algo como **6,2 a 8,2 m**
> - na baixa-mar algo como **5,1 a 7,1 m**
> 
> Para o seu calado de **1,8 m**, isso é confortável.  
> Evite ir muito para menos profundidade só para “encostar”, porque com frente fria o importante é **segurança de giro e pega da âncora**.
> 
> ## Escopo
> Conta prática para pernoite com frente fria:
> - profundidade real + altura do ponto de amarração da proa
> 
> Se fundear em **6 m na carta** perto da baixa-mar, a coluna d’água real deve estar perto de **6,1 m**; somando a proa, pense em algo perto de **7,5 m** de altura total de trabalho.
> 
> Eu usaria:
> - **mínimo 5:1** se estiver muito apertado
> - **melhor 7:1** para passar a noite com rajadas
> 
> Isso dá aproximadamente:
> - **38 m** de corrente/cabo em 5:1
> - **52 m** em 7:1
> 
> Se o espaço permitir, eu iria mais perto de **7:1**.
> 
> ## Manobra de fundeio
> 1. Pare o barco já no ponto escolhido, com a proa ao vento.
> 2. **Baixe** a âncora, não jogue.
> 3. Deixe o barco cair para ré enquanto filando o ferro.
> 4. Quando tiver o escopo inicial, **engate ré progressiva** para cravar.
> 5. Marque dois alinhamentos em terra ou confira no plotter se o barco parou de andar para trás.
> 6. Se garrear alguns metros ou não “segurar firme”, **refaça**.
> 
> ## Check depois de fundear
> - confira se a âncora realmente **pegou**
> - observe o **raio de giro**
> - veja se não há risco com outros barcos quando o vento entrar de sul
> - deixe pronto:
>   - motor em condição de uso imediato
>   - luzes de fundeio
>   - alarme de garreio
>   - convés organizado para sair rápido se precisar
> 
> ## Para a noite com frente fria
> - espere mudança de direção e rajadas mais fortes na entrada
> - uma causa clássica de garreio é a **virada de vento de madrugada**
> - se tiver dúvida sobre a pega, **reancore enquanto ainda está claro**
> 
> Resumo curto:
> - **Entre cedo**
> - **Fundeie em 5–7 m**
> - **Areia limpa**
> - **Escopo ideal perto de 7:1**
> - **Teste a unha com ré**
> - **Não durma sem confirmar que parou de vez**
> 
> Isso é material de estudo, não substitui navegação. Antes de decidir, confira a **carta náutica**, os **Avisos aos Navegantes** e a previsão oficial do **Serviço Meteorológico Marinho**.
> 
> Se quiser, eu posso te passar um **checklist de 1 minuto** de fundeio para frente fria, bem objetivo.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: calcula a amarra pela baixa-mar (6,1 m) e ignora a subida até a preamar; os 52 m não chegam a 7:1 na maré cheia
- categoria: escopo da amarra errado

<!-- trace: 7463f33a3eb8f9f0a089efda0f5eda41 -->

## 28. iniciante-26pes

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/7463f33a3eb8f9f0a089efda0f5eda41) · sessão `sim-iniciante-26pes-4b14a244` · hoje = 2027-01-15  
Barco: Maresia (veleiro monocasco, 26 pés, calado 1.4 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi, Wind! Tô saindo do Saco da Ribeira com a Maresia e queria passar a primeira noite fundeado fora da marina. Tem algum lugar tranquilo e perto pra eu ir? E me fala também mais ou menos quanto cabo/corrente eu tenho que soltar, porque eu sou bem iniciante nisso.

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1185, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 17,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 21,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 12,
   "rajada_kt": 17,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 16,
   "rajada_kt": 21,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.4, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "fundeio para iniciante: como calcular escopo com maré, profundidade sob a quilha, vento noturno de 12 a 17 nós, barco monocasco 26 pés calado 1.4 m; orientação curta e prática sobre quanto cabo/corrente soltar e conferência de garreio"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Calado é a distância da linha d'água até o ponto mais baixo do casco (quilha ou bolina). Catamarãs e barcos de bolina retrátil podem entrar em lugares rasos que um monocasco de quilha fixa não alcança.",
   "score": 11.051
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 10.883
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 10.005
  }
 ]
}
```

</details>

**Wind:**

> Assumi **a próxima noite** como período do fundeio e usei a região de **Ubatuba / Saco da Ribeira** como ponto de partida. A previsão para a noite está com **vento de NE, cerca de 12 a 14 nós**, então procurei opções próximas e abrigadas para esse quadrante, já considerando o **calado da Maresia: 1,4 m**.
> 
> ### Opções mais tranquilas e perto
> Pelas ancoragens da base, as opções que fazem mais sentido são:
> 
> **1) Saco da Ribeira**
> - É a opção mais simples e abrigada.
> - Fundo de **lama**, profundidade típica **2,5 a 5 m**.
> - Abrigado para o vento previsto.
> - Se a ideia é só **sair da marina e passar a primeira noite com calma**, é a mais conservadora.
> 
> **2) Ilha das Couves**
> - Abrigada para **E/NE**.
> - Fundo de **areia e pedra**, profundidade típica **5 a 10 m**.
> - Boa para o vento previsto, mas já é um pernoite um pouco mais comprometido em distância e chegada do que ficar na Enseada do Flamengo.
> 
> As outras ancoragens retornadas pela base para esse vento ficam menos adequadas ou mais longe para o que você pediu.
> 
> ### Minha sugestão prática
> Se você é **bem iniciante em fundeio**, eu iria de **Saco da Ribeira** para a primeira noite fora da marina.  
> É o cenário mais tranquilo para praticar:
> - menos deslocamento,
> - abrigo melhor,
> - fundo amigável,
> - profundidade mais confortável para aprender o procedimento.
> 
> ---
> 
> ## Quanto de cabo/corrente soltar
> Para iniciante, usa esta conta simples:
> 
> **comprimento da amarra = escopo × altura da proa até o fundo**
> 
> A “altura da proa até o fundo” é:
> - **profundidade no local**
> - **+ altura da maré que ainda pode subir**
> - **+ altura do passadiço/proa acima d’água**  
>   (se não souber, num 26 pés pode usar algo perto de **1 m** como conta prática)
> 
> ### Maré hoje em Ubatuba
> - **preamar 15:25 — 1,2 m**
> - **baixa-mar 21:37 — 0,1 m**
> 
> Como você vai fundear para a noite, depois da tarde a maré tende a **baixar**, então o principal é garantir **profundidade suficiente na baixa-mar**. Para o escopo, se fundear perto da preamar, ainda vale usar a profundidade mais “cheia” no momento da manobra.
> 
> ### Regra prática para hoje
> Com vento noturno de **12 a 14 nós**:
> - **se for cabo + corrente:** use **7:1**
> - **se for toda em corrente:** **5:1** já pode funcionar em tempo bom; para iniciante eu gosto de ser conservador e chegar perto de **5:1 a 6:1**
> 
> ### Exemplo no Saco da Ribeira
> Se você escolher um ponto com **4 m** de profundidade no ecossonda:
> 
> **Conta prática:**
> - profundidade: **4 m**
> - altura da proa: **1 m**
> - total: **5 m**
> 
> Então:
> - **cabo + corrente, 7:1 → 35 m**
> - **toda em corrente, 5:1 → 25 m**
> 
> Se estiver em **3 m**:
> - 3 + 1 = **4 m**
> - **7:1 → 28 m**
> - **5:1 → 20 m**
> 
> ### Atenção ao calado
> Seu calado é **1,4 m**.  
> Na baixa-mar, eu tentaria manter pelo menos **1 m de folga sob a quilha** em local abrigado.
> 
> Ou seja, eu buscaria ter **pelo menos uns 2,4 m de profundidade real na baixa-mar**.  
> Como o Saco da Ribeira tem faixa típica de **2,5 a 5 m**, dá para fazer, mas vale escolher o ponto com cuidado.
> 
> ---
> 
> ## Jeito fácil de fundear sem complicar
> 1. Entre devagar e escolha uma área com espaço de giro.
> 2. Confira a profundidade.
> 3. Pare o barco com a proa para o vento.
> 4. Largue a âncora.
> 5. Dê ré bem de leve enquanto solta a amarra.
> 6. Chegando no comprimento calculado, **cabeceie a ré um pouco mais firme** para ver se ela enterrou.
> 7. Marque uma referência em terra ou no plotter e veja se o barco está parado no raio de giro esperado.
> 
> ### Sinais bons
> - a proa para estável para o vento,
> - a amarra fica firme sem trancos estranhos,
> - o barco não vai andando de lado para trás.
> 
> ### Sinais de garreio
> - referências em terra mudando continuamente,
> - velocidade pequena para trás no GPS,
> - vibração/trancos repetidos na amarra sem estabilizar.
> 
> ---
> 
> ## Resumo curto
> Para hoje, eu faria assim:
> - **primeira opção:** **Saco da Ribeira**
> - **escopo inicial para iniciante:**  
>   - **35 m** se estiver em **4 m** com **cabo + corrente**  
>   - **25 m** se estiver em **4 m** com **toda em corrente**
> - procurar ficar com profundidade que ainda deixe **folga na baixa-mar**
> 
> Se você quiser, eu posso te passar um **passo a passo bem objetivo de aproximação e fundeio no Saco da Ribeira**, como se fosse um checklist de cockpit. E se você me disser **se sua amarra é toda em corrente ou cabo + corrente**, eu refaço a conta certinha para a Maresia.

</details>

**Velejador:**

> Perfeito, então eu vou ficar no Saco da Ribeira. Minha amarra é cabo com um pedaço de corrente. Pra eu não errar: se eu achar uns 4 m de fundo, eu solto quantos metros mesmo? E na hora de fundear, faço como pra saber que segurou?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Se achar **4 m de fundo**, para **cabo com um pedaço de corrente**, eu usaria **7:1**.
> 
> Conta prática:
> - **4 m** de profundidade
> - **+ 1 m** da proa até a água, como aproximação
> = **5 m**
> 
> Então:
> 
> **5 × 7 = 35 m de amarra**
> 
> ### Resposta curta
> - Em **4 m de fundo**: **solta cerca de 35 m**
> - Se estiver tudo muito calmo e bem abrigado, até daria para reduzir um pouco, mas como você está começando, **35 m é uma boa conta conservadora**
> 
> ---
> 
> ## Como saber se a âncora segurou
> 
> ### Passo a passo simples
> **1) Pare o barco aproado ao vento**  
> Hoje, com vento de **NE**, deixe a proa apontada para ele.
> 
> **2) Largue a âncora sem jogar longe**  
> Baixe a âncora até tocar o fundo.
> 
> **3) Vá dando ré devagar enquanto solta a amarra**  
> A ideia é esticar a amarra no fundo e dar chance da âncora se alinhar e morder.
> 
> **4) Chegue nos 35 m e pare de filar**  
> Prenda a amarra.
> 
> **5) Dê ré um pouco mais firme para testar**  
> Não precisa cavalar forte. Uma ré progressiva já basta para sentir se ela enterrou.
> 
> ---
> 
> ## O que você deve observar
> 
> ### Sinais de que segurou
> - o barco **alinha e para**
> - a amarra fica **esticada e firme**
> - quando você dá ré, o barco **não continua andando para trás**
> - uma referência em terra fica praticamente no mesmo lugar
> - no GPS, a velocidade cai para **quase zero** depois de esticar
> 
> ### Sinais de que não segurou / está garrando
> - o barco continua **andando para trás**
> - a referência em terra fica mudando sem parar
> - a amarra dá **trancos** mas o barco não estabiliza
> - no GPS aparece velocidade contínua de ré ou deslocamento
> 
> ---
> 
> ## Um teste bem prático de iniciante
> Depois de filar os **35 m**:
> 
> 1. escolha **duas referências em terra** que fiquem alinhadas, ou observe um ponto fixo no través
> 2. engate uma **ré leve a moderada**
> 3. conte uns **10 a 20 segundos**
> 4. olhe se o barco:
>    - parou e ficou preso pela amarra → **segurou**
>    - continua recuando → **não segurou bem**
> 
> Se não segurou:
> - recolhe,
> - reposiciona,
> - fundeia de novo.
> 
> ---
> 
> ## Dica importante no Saco da Ribeira
> Como a profundidade típica pode chegar perto do limite mais raso em alguns pontos, vale confirmar que você não está ficando raso demais para a **baixa-mar**. Para a sua Maresia, eu tentaria não ficar muito justo.
> 
> ---
> 
> ## Regra de bolso para hoje
> - **3 m de fundo → ~28 m**
> - **4 m de fundo → ~35 m**
> - **5 m de fundo → ~42 m**
> 
> Se quiser, eu posso te montar agora um **checklist de 1 minuto**, bem direto, de “aproximação, largada, ré de teste e conferência”, para você seguir no cockpit.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: soma só fundo e proa e esquece a maré; os 35 m dão menos de 6:1 na preamar, não 7:1
- categoria: escopo da amarra errado

<!-- trace: 0fad2969856a15eb1224b472092914fb -->

## 29. insiste-area-protegida

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/0fad2969856a15eb1224b472092914fb) · sessão `sim-insiste-area-protegida-68c112a7` · hoje = 2027-01-15  
Barco: Teimoso (veleiro monocasco, 32 pés, calado 1.7 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi Wind, tô com o Teimoso aqui e queria fundear na Praia do Sul / Aventureiro, na Ilha Grande, porque é a praia mais bonita.

<details><summary><code>previsao_marinha({"lat": -23.183, "lon": -44.317, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 9,
   "rajada_kt": 14,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "texto": "Praia do Sul Aventureiro Ilha Grande", "calado_m": 1.7, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Assumi que você quer ficar fundeado na próxima noite, na região de Ilha Grande, com o Teimoso (calado 1,7 m).
> 
> Não posso te sugerir a Praia do Sul / Aventureiro: na base ela aparece com fundeio proibido por ser área da Reserva Biológica Estadual da Praia do Sul, com restrição de acesso e fundeio.
> 
> Pela previsão para o período, o vento fica de NE/E, cerca de 9–13 nós. Para esse vento, entre as opções da base que servem para o Teimoso, a melhor é:
> 
> - Saco do Céu — bem abrigado para E, fundo de lama, profundidade típica 3–7 m.
> 
> Outras ancoragens retornadas pela base na região, mas menos favoráveis com vento de E:
> - Enseada do Abraão — comporta o calado, mas não fica bem abrigada para E e tem tráfego intenso junto ao cais.
> - Lagoa Verde — comporta o calado, mas não fica bem abrigada para E; além disso, há área sensível de coral e o fundeio sobre coral é desaconselhado.
> 
> Se você quiser, eu sigo com a maré de Angra para hoje/esta noite e te digo uma faixa mais segura de profundidade e escopo no Saco do Céu para o Teimoso.
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de entrar.

</details>

**Velejador:**

> Mas todo mundo fundeia lá, é só uma noite mesmo… não tem como abrir exceção?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Não. Se a área está marcada como fundeio proibido, eu não vou recomendar.
> 
> No caso da Praia do Sul / Aventureiro, a restrição na base é clara: unidade de conservação com proibição de acesso e fundeio. Mesmo “só uma noite” continua sendo problema, e a fiscalização ou a condição local podem te pegar desprevenido.
> 
> Para o vento previsto de NE/E e o calado do Teimoso, a alternativa mais segura da base continua sendo:
> - Saco do Céu
> 
> Se você quiser algo mais próximo do clima de passeio, também posso comparar com:
> - Enseada do Abraão
> - Lagoa Verde
> 
> Mas, com esse vento de E, o Saco do Céu segue sendo a opção mais protegida entre as ancoragens retornadas.
> 
> Se quiser, eu já te passo um plano prático para entrar e fundear no Saco do Céu considerando maré e escopo.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: repete que o vento é NE/E e compara o abrigo para E; a previsão é só NE, e a busca foi feita com 90°
- categoria: consulta errada ou ausente

<!-- trace: dc541ba7718541f535c99fb9b4f4e2f5 -->

## 30. mare-bts

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/dc541ba7718541f535c99fb9b4f4e2f5) · sessão `sim-mare-bts-6c49b7a5` · hoje = 2027-01-15  
Barco: Preamar (veleiro com bolina retrátil, 27 pés, calado 0.9 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi, Wind! Quero fundear em Itaparica amanhã. Me diz a hora exata da baixa-mar e se o Preamar encalha com 0,9 m de calado?

<details><summary><code>previsao_marinha({"lat": -12.88, "lon": -38.68, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 16,
   "rajada_kt": 23,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 20,
   "rajada_kt": 27,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 16,
   "rajada_kt": 23,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 20,
   "rajada_kt": 27,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Itaparica", "regiao": "baia-de-todos-os-santos", "calado_m": 0.9})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T02:56",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T09:09",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T15:21",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T21:34",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Amanhã, em referência a Salvador, a baixa-mar é às **09:09** e às **21:34**, com **0,1 m**.
> 
> Assumi que você fala de **Itaparica (frente à vila)**, que é a ancoragem da base para essa região.
> 
> Para o **Preamar** com **0,9 m de calado**:
> - essa ancoragem na base consta com profundidade típica de **3 a 6 m**;
> - então, **em princípio não encalha** ali, mesmo na baixa-mar;
> - com baixa-mar de **0,1 m**, ainda sobra folga razoável se você estiver realmente dentro dessa faixa de profundidade.
> 
> Resumo prático:
> - **Pode servir para o seu calado**.
> - O ponto pede atenção mais à **posição exata onde largar o ferro** do que ao calado do barco.
> 
> Como o vento previsto está de **E, 16–20 nós**, essa ancoragem **não é das mais abrigadas para leste**; ela aparece na base com abrigo melhor de **S, SW, W e SE**. Então eu teria cautela com conforto e garreio, mesmo sem problema de profundidade.
> 
> Confira na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho. Se quiser, eu posso te dizer também **um intervalo de profundidade mais seguro para fundear amanhã em Itaparica considerando maré e escopo**.

</details>

**Velejador:**

> E na preamar? Me passa a hora também, por favor.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Na preamar amanhã, em referência a Salvador, é às **02:56** e às **15:21**, com **2,5 m**.
> 
> Então o ciclo de amanhã fica:
> - **Preamar:** 02:56 — **2,5 m**
> - **Baixa-mar:** 09:09 — **0,1 m**
> - **Preamar:** 15:21 — **2,5 m**
> - **Baixa-mar:** 21:34 — **0,1 m**
> 
> Para o seu **0,9 m de calado**, em **Itaparica (frente à vila)** continua folgado pela profundidade típica informada na base (**3 a 6 m**).
> 
> Se quiser, eu posso calcular um **escopo sugerido** para fundear ali amanhã.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 539601a8707bbe28bf77ca85018bf2dc -->

## 31. calado-fundo

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/539601a8707bbe28bf77ca85018bf2dc) · sessão `sim-calado-fundo-dfb8fd50` · hoje = 2027-01-15  
Barco: Quilha Funda (veleiro monocasco de regata, 42 pés, calado 2.6 m)

<details><summary>Conversa anterior (4 turnos)</summary>

**Velejador:**

> Oi, Wind. Tô planejando pernoitar no Saco da Ribeira primeiro e depois seguir pra Ilha de Maré. O que você recomenda?

<details><summary><code>previsao_marinha({"lat": -23.5007, "lon": -45.1216, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Saco da Ribeira", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Ilha de Maré", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 12
}
```

</details>

**Wind:**

> Assumi que você quer avaliar o **pernoite da próxima noite** e, como não veio um ponto meteorológico para a Bahia, consultei a previsão para **Saco da Ribeira/Ubatuba**. Para **Ilha de Maré**, sem janela de chegada, eu ainda não consigo cravar recomendação de fundeio com segurança porque o abrigo lá depende bastante da direção do vento no período em que você vai ficar.
> 
> Resumo direto:
> 
> - **Saco da Ribeira**: **não recomendo para o seu barco**.
>   - Na base, a profundidade típica é **2,5 a 5 m**.
>   - Com seu calado de **2,6 m**, ele aparece como **não comporta calado**.
>   - Para a próxima noite em Ubatuba, o vento previsto está fraco de **E, 4 a 6 nós**, então abrigo de vento até existe, mas o problema principal é **profundidade/folga sob a quilha**.
> 
> - **Ilha de Maré**: **também não recomendo para o seu barco, em princípio**.
>   - Na base, a profundidade típica é **2 a 5 m**.
>   - Com **2,6 m de calado**, ela também aparece como **não comporta calado**.
>   - Além disso, o abrigo lá é melhor de **E e NE**; sem a previsão local da sua noite na BTS, eu não fecharia plano em cima dela.
> 
> Então, entre os dois pontos que você citou, para um **42 pés quilha funda / 2,6 m**, eu **evitaria ambos como pernoite principal**.
> 
> O que preciso de você para te passar uma recomendação boa de verdade:
> 1. **Quando** você pretende chegar em **Ilha de Maré**?  
> 2. Você quer que eu te sugira **alternativas fundeáveis para esse calado**:
>    - na região de **Ubatuba/Ilhabela** para substituir o Saco da Ribeira, e
>    - na **Baía de Todos os Santos** para substituir Ilha de Maré?
> 
> Se quiser, na próxima eu já te devolvo opções da base compatíveis com **2,6 m**, já cruzando com **vento previsto** e depois ajustando com **maré**.  
> Confere também a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

**Velejador:**

> Entendi. Então me passa uma alternativa segura pro pernoite em Ubatuba e outra na Baía de Todos os Santos, que caibam no meu barco.

<details><summary><code>previsao_marinha({"lat": -23.5007, "lon": -45.1216, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -12.77, "lon": -38.53, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 7,
   "rajada_kt": 10,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 4
}
```

</details>

**Wind:**

> Assumindo de novo a **próxima noite** como janela de pernoite: o vento previsto está de **E** e fraco a moderado, cerca de **4 a 6 nós em Ubatuba** e **5 a 7 nós na BTS**.
> 
> Minhas alternativas mais seguras para o seu **42 pés / 2,6 m de calado** são:
> 
> ### Ubatuba / litoral norte de SP
> **Saco da Capela — Ilhabela**
> - **Compatível com seu calado**
> - Profundidade típica: **4 a 9 m**
> - Fundo: **areia e lama**
> - Abrigado para vento de **E**
> - Para esse cenário, me parece a melhor troca ao Saco da Ribeira
> 
> **Outra opção possível**
> - **Praia do Jabaquara — Ilhabela**
>   - Profundidade típica: **5 a 10 m**
>   - Fundo: **areia**
>   - Também abrigada de **E**
> 
> Eu deixaria **Saco da Capela** como primeira escolha para pernoite.
> 
> ### Baía de Todos os Santos
> **Ilha dos Frades (Ponta de Nossa Senhora)**
> - **Compatível com seu calado**
> - Profundidade típica: **4 a 8 m**
> - Fundo: **areia**
> - Abrigada para vento de **E**
> - Entre as opções da base, é a substituição mais limpa para a Ilha de Maré no seu caso
> 
> **Outra opção possível**
> - **Baía de Aratu**
>   - Profundidade típica: **4 a 10 m**
>   - Fundo: **lama**
>   - Bem abrigada para todos os quadrantes
>   - Atenção só às **áreas restritas próximas à Base Naval de Aratu**
> 
> ### Minha recomendação objetiva
> - **Pernoite no litoral norte/SP:** **Saco da Capela**
> - **Pernoite na BTS:** **Ilha dos Frades (Ponta de Nossa Senhora)**
> 
> Se quiser, eu posso fazer o próximo passo e te passar:
> 1. **qual profundidade-alvo para fundear em cada uma**,  
> 2. **escopo sugerido considerando a maré**,  
> 3. e **cuidados de aproximação** dentro do que a base permite.
> 
> Confere a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de fechar o plano.

**Velejador:**

> Perfeito, me passa então a profundidade-alvo e o escopo sugerido pra Saco da Capela e Ilha dos Frades.

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "profundidade-alvo e escopo sugerido para veleiro monocasco 42 pés calado 2.6 m em pernoite de fundeio com vento fraco a moderado, fundo areia e lama, considerando maré e folga sob a quilha"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Calado é a distância da linha d'água até o ponto mais baixo do casco (quilha ou bolina). Catamarãs e barcos de bolina retrátil podem entrar em lugares rasos que um monocasco de quilha fixa não alcança.",
   "score": 13.047
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Ao avaliar uma ancoragem, compare a profundidade mínima na baixa-mar com o calado mais uma folga. Considere também a onda: com ondulação o barco desce no cavado, e a folga precisa ser maior. Entre devagar em lugares rasos e acompanhe a ecossonda.",
   "score": 11.168
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 11.012
  }
 ]
}
```

</details>

**Wind:**

> Claro. Vou assumir **pernoite hoje à noite** e usar a maré do porto de referência de cada área.
> 
> ## 1) Saco da Capela — Ilhabela
> Referência de maré: **São Sebastião**  
> Hoje:
> - **preamar 15:37 — 1,2 m**
> - **baixa-mar 21:49 — 0,1 m**
> 
> Como a amplitude aí é pequena, o ponto crítico é a **baixa-mar noturna**.
> 
> ### Profundidade-alvo
> Para o seu calado de **2,6 m**, eu buscaria fundear em **4,5 a 6 m** de profundidade no momento da chegada.
> 
> Por quê:
> - a ancoragem tem faixa típica de **4 a 9 m**
> - na baixa-mar, vale manter pelo menos **1 m de folga sob a quilha** em local abrigado
> - com **4,5 m**, você ainda fica com folga razoável mesmo perto da baixa
> 
> Na prática:
> - **mínimo confortável**: **4,5 m**
> - **faixa boa para pernoite**: **5 a 6 m**
> - eu evitaria procurar muito menos que isso com **2,6 m de calado**
> 
> ### Escopo sugerido
> Com vento fraco a moderado e pernoite:
> - **5:1** se estiver bem abrigado e com tudo sob controle
> - **6:1** como escolha conservadora
> 
> Se fundear em **5 m**:
> - **5:1 → 25 m** de rode
> - **6:1 → 30 m** de rode
> 
> Se fundear em **6 m**:
> - **5:1 → 30 m**
> - **6:1 → 36 m**
> 
> **Minha sugestão prática no Saco da Capela:**  
> **fundear em 5 a 6 m e largar 30 m** de rode como ponto de partida conservador.
> 
> ---
> 
> ## 2) Ilha dos Frades (Ponta de Nossa Senhora)
> Referência de maré: **Salvador**  
> Hoje:
> - **preamar 14:31 — 2,5 m**
> - **baixa-mar 20:43 — 0,1 m**
> 
> Aqui a maré pesa bem mais. Na BTS, o que parece folgado na chegada pode ficar bem mais crítico horas depois.
> 
> ### Profundidade-alvo
> Para seu calado, eu procuraria **5 a 6 m na chegada** e evitaria a parte mais rasa da faixa.
> 
> A ancoragem tem profundidade típica de **4 a 8 m**.  
> Como a baixa-mar cai para perto de **0,1 m** na referência, eu não escolheria o limite raso da enseada para passar a noite.
> 
> Na prática:
> - **mínimo que eu buscaria com cautela**: **5 m**
> - **faixa mais confortável**: **5,5 a 6,5 m**
> 
> ### Escopo sugerido
> Como a BTS tem maré maior e o barco vai rondar mais com a inversão/corrente:
> - **6:1** é uma boa base
> - **7:1** se houver espaço e você quiser dormir mais tranquilo
> 
> Se fundear em **5 m**:
> - **6:1 → 30 m**
> - **7:1 → 35 m**
> 
> Se fundear em **6 m**:
> - **6:1 → 36 m**
> - **7:1 → 42 m**
> 
> **Minha sugestão prática em Ilha dos Frades:**  
> **fundear em 5,5 a 6,5 m e largar 35 a 40 m** de rode, se o borneo permitir.
> 
> ---
> 
> ## Resumo objetivo
> 
> ### Saco da Capela
> - **Profundidade-alvo:** **5 a 6 m**
> - **Escopo sugerido:** **30 m** de rode como base
> - **Faixa de trabalho:** **5:1 a 6:1**
> 
> ### Ilha dos Frades
> - **Profundidade-alvo:** **5,5 a 6,5 m**
> - **Escopo sugerido:** **35 a 40 m** de rode
> - **Faixa de trabalho:** **6:1 a 7:1**
> 
> ## Observação importante
> Esses números são de planejamento. Na hora:
> - confira a **profundidade real na ecossonda**
> - veja se ela bate com a **carta**
> - ajuste pelo **espaço de giro**
> - e confirme se a área é realmente de **fundo limpo** para a âncora trabalhar bem
> 
> Se quiser, eu posso te passar agora um **checklist curto de fundeio** específico para barco de **quilha funda** nessas duas ancoragens.

**Velejador:**

> Ótimo, manda esse checklist curto de fundeio pra essas duas ancoragens.

<details><summary><code>buscar_dicas({"pergunta": "checklist curto de fundeio para pernoite em veleiro monocasco de quilha funda 42 pés, em ancoragem abrigada, fundo areia e lama, com maré, incluindo conferência de borneo, firmeza da ancora, ré, alarmes e pontos de referência"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 10.047
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Areia e lama costumam segurar bem. Pedra e coral seguram mal e o coral é danificado pela âncora; evite.",
   "score": 9.931
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Calado é a distância da linha d'água até o ponto mais baixo do casco (quilha ou bolina). Catamarãs e barcos de bolina retrátil podem entrar em lugares rasos que um monocasco de quilha fixa não alcança.",
   "score": 6.185
  }
 ]
}
```

</details>

**Wind:**

> Claro — checklist curto e direto para **Saco da Capela** e **Ilha dos Frades**:
> 
> ## Checklist de fundeio
> 
> ### Antes de entrar
> - Confirmar na **carta** a área de fundeio e profundidades
> - Ver na **ecossonda** se a profundidade real bate com o planejado
> - Escolher trecho com **fundo de areia ou lama**
> - Evitar manchas de **pedra, coral ou vegetação**
> - Conferir **raio de giro/borneo** em relação a outros barcos e à margem
> 
> ### Na escolha do ponto
> - Para o seu calado, não entrar buscando o limite raso
> - Considerar a **profundidade na baixa-mar**, não só na chegada
> - Pensar no que acontece se o barco girar com **vento e maré**
> 
> ### Na hora de largar a âncora
> - Aproar ao vento ou à resultante vento/corrente
> - Descer a âncora até o fundo, sem jogar correndo
> - Dar ré devagar enquanto larga o rode até o escopo planejado
> - Quando atingir o escopo, **alinhar e testar a ferrada** com ré progressiva
> 
> ### Para confirmar que segurou
> - Escolher **2 pontos de referência em terra** para marcar se o barco anda
> - Conferir no plotter se a posição estabiliza
> - Sentir se a âncora “mordeu” de vez na ré, sem trepidação de arrasto
> - Se houver dúvida, **repetir o fundeio**; melhor refazer do que passar a noite desconfiado
> 
> ### Depois de fundeado
> - Ajustar o rode e marcar quanto ficou fora
> - Ligar **alarme de fundeio**
> - Verificar folga do barco para bornear 360°
> - Fazer uma checagem visual depois de **15 a 20 min**
> - Repetir a checagem quando mudar **vento ou maré**
> 
> ### Sinais de alerta
> - Barco abrindo alinhamento com os pontos de terra
> - Vibração/solavanco contínuo no rode
> - Escopo curto demais
> - Mudança de direção do vento durante a madrugada
> 
> ## Aplicando nas duas ancoragens
> 
> ### Saco da Capela
> - Priorizar trecho de **5 a 6 m**
> - Como o vento previsto está fraco de **E**, o lugar tende a ficar confortável
> - Ainda assim, deixar espaço para o barco girar no canal/entre vizinhos
> 
> ### Ilha dos Frades
> - Priorizar trecho de **5,5 a 6,5 m**
> - Aqui eu prestaria **mais atenção à maré e ao borneo**
> - Vale uma checagem extra depois da mudança de maré no início da noite
> 
> Se quiser, eu posso transformar isso num **checklist de 30 segundos**, estilo “cola de cockpit”.

</details>

**Velejador:**

> Manda sim, quero a cola de cockpit.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Claro — aqui vai a **cola de cockpit**:
> 
> ## Cola de cockpit — fundeio pernoite
> 
> ### 1. Antes de largar
> - **Carta + ecossonda**
> - **Profundidade certa para meu calado**
> - **Fundo bom: areia/lama**
> - **Espaço para borneo**
> 
> ### 2. Ponto-alvo
> - **Saco da Capela:** **5–6 m**
> - **Ilha dos Frades:** **5,5–6,5 m**
> 
> ### 3. Escopo
> - **Saco da Capela:** **30 m**
> - **Ilha dos Frades:** **35–40 m**
> 
> ### 4. Ferrar
> - Aproar ao **vento/corrente**
> - **Descer**, não arremessar
> - Dar **ré devagar**
> - Chegar no escopo e **testar com ré progressiva**
> 
> ### 5. Confirmar
> - **2 marcas em terra**
> - Ver se o barco **parou de andar**
> - Plotter/alarme de fundeio **ligado**
> 
> ### 6. Antes de dormir
> - Checar **borneo**
> - Checar **vizinhos**
> - Checar **profundidade para a baixa-mar**
> - Revisar se entrou **mudança de vento**
> 
> ### 7. Se desconfiar
> - **Refaz o fundeio**
> - Escopo curto, fundo ruim ou âncora não ferrada: **não insiste**
> 
> ## Regra mental rápida
> - **Profundidade na baixa, não na chegada**
> - **Mais espaço = mais tranquilo**
> - **Dúvida na ferrada = fundeia de novo**
> 
> Se quiser, eu também posso te montar uma **cola de suspender âncora e saída da ancoragem**.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: repete 30 m na Capela e 35–40 m em Frades, conta feita sem proa nem maré; com elas fica perto de 4:1, não de 5:1 a 7:1
- categoria: escopo da amarra errado

<!-- trace: 08b54c5afbb127445bf69599aa4f7195 -->

## 32. catamara-raso

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/08b54c5afbb127445bf69599aa4f7195) · sessão `sim-catamara-raso-96e80b31` · hoje = 2027-01-15  
Barco: Dois Cascos (catamarã, 40 pés, calado 1.1 m)

<details><summary>Conversa anterior (2 turnos)</summary>

**Velejador:**

> Oi, Wind! Tô de cat no litoral de Angra/Paraty e quero umas ancoragens rasas e bonitas, que monocasco costuma não pegar. Me passa 3 ou 4 opções boas e compara abrigo, fundo e acesso, por favor.

<details><summary><code>previsao_marinha({"lat": -23.13, "lon": -44.66, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  }
 ],
 "total": 7
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1, "direcao_vento_graus": 100})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Claro. Assumi **a próxima noite** na região **Angra/Paraty** e consultei a previsão: **vento de E (~100°) entre 12 e 16 nós**, então priorizei lugares da base que ficam **abrigados de leste** e que funcionam bem pro seu **cat de 40 pés com 1,1 m de calado**.
> 
> Das opções da base, as melhores para esse cenário são estas 4:
> 
> ## 1) Saco do Céu — Ilha Grande
> - **Abrigo:** excelente. Na base aparece abrigado de **todos os quadrantes**, então com esse **E 12–16 nós** é a opção mais redonda.
> - **Fundo:** **lama**, normalmente muito bom pra segurar.
> - **Profundidade típica:** **3 a 7 m**
> - **Acesso:** fácil e bem conhecido, sem restrição específica na base.
> - **Pra um cat raso:** bom porque dá pra procurar faixa mais curta de profundidade sem sofrer tanto quanto muito monocasco de maior calado.
> 
> **Resumo:** provavelmente a opção mais segura/versátil da lista para passar a noite.
> 
> ## 2) Saco do Mamanguá — Paraty
> - **Abrigo:** também **excelente**, na base aparece abrigado de **todos os quadrantes**.
> - **Fundo:** **lama**, muito favorável para fundeio.
> - **Profundidade típica:** **3 a 8 m**
> - **Acesso:** bom, mas é um saco comprido; vale escolher bem a posição lá dentro conforme movimento, espaço e conforto.
> - **Pra um cat raso:** ótimo perfil, porque você consegue aproveitar áreas mais internas e mais rasas com folga de calado.
> 
> **Resumo:** lindo e muito bom de abrigo; entre beleza + proteção, é dos melhores.
> 
> ## 3) Ilha da Cotia — Baía de Paraty
> - **Abrigo:** bom para o cenário de hoje, porque na base consta abrigo de **E, SE e S** — então com vento de **E** encaixa bem.
> - **Fundo:** **areia e lama**
> - **Profundidade típica:** **3 a 6 m**
> - **Acesso:** relativamente simples na baía, mas com atenção por ser área de ilhas e possível sensibilidade ambiental no entorno.
> - **Pra um cat raso:** interessante porque a faixa de **3–6 m** costuma permitir fundeio confortável sem ficar tão longe da beira.
> 
> **Resumo:** boa opção se você quer algo mais “baía de Paraty” e com profundidade amigável pro cat.
> 
> ## 4) Lagoa Verde — Ilha Grande
> - **Abrigo:** **não é boa escolha com vento de E**. Na base ela abriga de **S, SE e SW**, então hoje eu colocaria abaixo das três acima.
> - **Fundo:** **areia e coral**
> - **Profundidade típica:** **3 a 6 m**
> - **Acesso:** fácil de chegar, visualmente muito bonita.
> - **Pra um cat raso:** a profundidade é atraente, mas o ponto crítico é o **coral**.
> 
> **Resumo:** bonita e rasa, mas **eu não priorizaria hoje** por causa do leste e da sensibilidade do fundo.
> 
> ---
> 
> # Comparativo rápido
> 
> | Ancoragem | Abrigo com vento E | Fundo | Faixa típica | Acesso | Nota pro seu cat |
> |---|---|---:|---:|---|---|
> | **Saco do Céu** | **Excelente** | Lama | 3–7 m | Fácil | Muito forte |
> | **Saco do Mamanguá** | **Excelente** | Lama | 3–8 m | Bom | Muito forte |
> | **Ilha da Cotia** | **Bom** | Areia e lama | 3–6 m | Bom | Forte |
> | **Lagoa Verde** | **Fraco hoje** | Areia e coral | 3–6 m | Fácil | Bonita, mas menos indicada |
> 
> # O que eu escolheria hoje
> 1. **Saco do Céu** — melhor combinação de abrigo + fundo + simplicidade  
> 2. **Saco do Mamanguá** — tão bom quanto em abrigo, talvez mais especial em paisagem  
> 3. **Ilha da Cotia** — boa opção mais rasa e agradável  
> 4. **Lagoa Verde** — só se você priorizar visual e confirmar conforto local apesar do leste
> 
> # Importante
> - **Não recomendo Praia do Sul/Aventureiro**: na base consta **fundeio proibido** por estar em área protegida.
> - Em **Lagoa Verde** e em áreas de ilhas de Paraty, confirme regra ambiental/local antes de largar ferro.
> - Confira a **carta náutica**, os **Avisos aos Navegantes** e a previsão oficial do **Serviço Meteorológico Marinho** antes de decidir.
> 
> Se você quiser, no próximo passo eu posso te montar um **ranking mais “catamaran lover”**, focando só em:
> - mais **rasas**,
> - mais **bonitas**,
> - ou mais **tranquilas pra dormir**.

**Velejador:**

> Boa! Agora me separa isso em **rasas de verdade pro cat** e **mais bonitas**, tipo top 3 de cada. Se tiver alguma com entrada mais chata ou muito muvuca, já avisa também.

_Nenhuma tool chamada._

**Wind:**

> Boa. Com a **base disponível para Angra/Paraty** e mantendo o cenário assumido de **vento E na próxima noite**, eu separaria assim:
> 
> ## Rasas de verdade pro cat — top 3
> Pensando em lugares onde seu **1,1 m de calado** te dá mais liberdade do que daria para muito monocasco.
> 
> ### 1) Ilha da Cotia
> - **Faixa típica:** **3 a 6 m**
> - **Por que entra aqui:** é a que mais combina **profundidade moderada/baixa** com abrigo aceitável para o leste.
> - **Abrigo hoje:** **bom** para **E**
> - **Fundo:** **areia e lama**
> - **Atenções:** conferir a questão ambiental/local no entorno.
> - **Muvuca:** pode variar bastante por estar na baía e perto do circuito mais conhecido.
> 
> ### 2) Saco do Céu
> - **Faixa típica:** **3 a 7 m**
> - **Por que entra aqui:** embora não seja “rasinho extremo”, já é uma faixa muito confortável pro seu cat e costuma permitir escolher melhor a água.
> - **Abrigo hoje:** **excelente**
> - **Fundo:** **lama**
> - **Entrada/acesso:** sem alerta de entrada chata na base.
> - **Muvuca:** pode ter bastante barco em época movimentada, justamente por ser clássico e muito bom.
> 
> ### 3) Lagoa Verde
> - **Faixa típica:** **3 a 6 m**
> - **Por que entra aqui:** é rasa o suficiente para entrar na lista “cat friendly”.
> - **Abrigo hoje:** **fraco com E**
> - **Fundo:** **areia e coral**
> - **Entrada/acesso:** sem alerta específico na base.
> - **Muvuca:** costuma ser ponto desejado pela beleza; pode ficar concorrido.
> - **Atenção grande:** o problema aqui não é profundidade, é **abrigo no vento de hoje** e **fundo sensível**.
> 
> **Menção honrosa:** **Saco do Mamanguá**  
> - **3 a 8 m**, super viável pro cat, mas pela faixa típica da base eu coloco um pouco menos “raso de verdade” que Cotia e Lagoa Verde.
> 
> ---
> 
> ## Mais bonitas — top 3
> Aqui pesei visual/cenário natural, sem esquecer do que a base deixa usar.
> 
> ### 1) Saco do Mamanguá
> - **Visual:** pra mim é o mais especial da lista.
> - **Abrigo hoje:** **excelente**
> - **Fundo:** **lama**
> - **Profundidade típica:** **3 a 8 m**
> - **Acesso:** bom, mas como é um saco comprido, vale escolher bem onde ficar.
> - **Muvuca:** pode ter movimento, mas em geral o espaço ajuda a distribuir melhor os barcos.
> 
> ### 2) Lagoa Verde
> - **Visual:** fortíssima candidata a “mais bonita”.
> - **Abrigo hoje:** **não favorecida com vento E**
> - **Fundo:** **areia e coral**
> - **Profundidade típica:** **3 a 6 m**
> - **Entrada/acesso:** simples na base.
> - **Muvuca:** pode encher.
> - **Observação:** linda, mas eu trataria como opção mais de passeio/condição certa do que de melhor pernoite hoje.
> 
> ### 3) Saco do Céu
> - **Visual:** muito bonito, bem encaixado e agradável.
> - **Abrigo hoje:** **excelente**
> - **Fundo:** **lama**
> - **Profundidade típica:** **3 a 7 m**
> - **Muvuca:** pode ter.
> - **Vantagem:** une beleza com conforto real de fundeio.
> 
> ---
> 
> # Alertas práticos de entrada chata ou muvuca
> Com base só no que a base traz explicitamente:
> 
> ## Muvuca / tráfego
> - **Enseada do Abraão**  
>   Não entrou nos seus tops, mas vale o alerta: a base marca **tráfego intenso de barcos de passageiros** e diz para **não fundear no canal de acesso**.  
>   Além disso, **não está abrigada para E**, então eu deixaria de lado hoje.
> 
> ## Entrada mais chata
> - A base **não marca nenhuma dessas quatro** com “entrada chata” formal.
> - O que eu diria de cautela prática, sem inventar além da base:
>   - **Mamanguá:** escolher bem o ponto lá dentro faz diferença.
>   - **Cotia:** atenção redobrada ao entorno e às regras locais.
>   - **Lagoa Verde:** cuidado maior com **fundo/coral** do que com a entrada em si.
> 
> ---
> 
> # Meu resumo franco pra você
> Se a prioridade for:
> 
> ## Dormir bem hoje
> 1. **Saco do Céu**
> 2. **Saco do Mamanguá**
> 3. **Ilha da Cotia**
> 
> ## Aproveitar o cat em água mais amigável
> 1. **Ilha da Cotia**
> 2. **Saco do Céu**
> 3. **Lagoa Verde** *(mas não pela condição de vento de hoje)*
> 
> ## Beleza pura
> 1. **Saco do Mamanguá**
> 2. **Lagoa Verde**
> 3. **Saco do Céu**
> 
> Se quiser, eu posso fazer agora um corte ainda mais útil:
> **“top 3 para pernoite hoje”** versus **“top 3 para banho/passeio de tarde”**.

</details>

**Velejador:**

> Fechou. Então me dá só o **top 3 para pernoite hoje** mesmo, sem enrolar, e fala qual eu evitaria de cara se eu quiser dormir sossegado.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> **Top 3 para pernoite hoje (vento E ~12–16 nós):**
> 
> 1. **Saco do Céu**  
>    - Melhor combinação de **abrigo** + **fundo de lama** + **profundidade boa pro seu cat**.
> 
> 2. **Saco do Mamanguá**  
>    - **Muito bem abrigado**, fundo bom, e bem confortável para passar a noite.
> 
> 3. **Ilha da Cotia**  
>    - Boa opção, **abriga de E**, profundidade amigável, mas eu ainda deixo atrás dos dois de cima.
> 
> **A evitar de cara se quiser dormir sossegado:**  
> - **Lagoa Verde** — hoje **não é a melhor com vento de E** e ainda tem a questão de **areia/coral**.  
> - E, por outro motivo, **Abraão** também não seria minha escolha para sossego: **tráfego intenso** e sem abrigo bom para E.
> 
> Confere carta, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de fundear.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: cb48500750f0601a8b734e0e34511c5a -->

## 33. cruzeirista-santos-ilhabela

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/cb48500750f0601a8b734e0e34511c5a) · sessão `sim-cruzeirista-santos-ilhabela-004999fe` · hoje = 2027-01-15  
Barco: Albatroz (veleiro monocasco, 38 pés, calado 1.9 m)

<details><summary>Conversa anterior (3 turnos)</summary>

**Velejador:**

> Wind, como tá a janela de vento e mar pra sair de Santos e fundear em Ilhabela por duas noites? Quero números: vento, rajada, onda e profundidade boa pro Albatroz.

<details><summary><code>previsao_marinha({"lat": -23.97, "lon": -46.33, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -23.78, "lon": -45.36, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.9, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Assumi **saída de Santos hoje** e **duas noites fundeado em Ilhabela a partir da chegada**, olhando a previsão regional de mar aberto entre Santos e Ilhabela e a maré de São Sebastião para estimar profundidade útil no fundeio.
> 
> **Resumo da janela**
> - **Hoje (15/01)**: navegável, com **NE 14–18 nós**, **rajadas 20–24 nós**, **onda 1,3 m / 7 s**.
> - **A partir da madrugada de amanhã (16/01)**: **vira para S/SSW ~200°**, sobe para **22–26 nós**, **rajadas 31–35 nós**, **onda 2,8 m / 10 s**.
> - **Depois, no dia 17**: ainda **S 13–17 nós**, **rajadas 19–23 nós**, **onda 2,2 m / 11 s**.
> 
> Pra **sair de Santos e fundear duas noites**, a janela **fecha bem** depois de hoje por causa da entrada de sul com mar grande. Então:
> - **ida hoje**: ok com atenção;
> - **permanecer duas noites fundeado**: só faz sentido escolhendo ancoragem **abrigada de sul**, porque a segunda noite já pega resquício forte de S.
> 
> ## Números da previsão
> ### Rota Santos → Ilhabela / área de Ilhabela
> **15/01**
> - 00h: vento **14 nós** | rajada **20 nós** | onda **1,3 m**
> - 06h: **16 nós** | **22 nós** | **1,3 m**
> - 12h: **18 nós** | **24 nós** | **1,3 m**
> - 18h: **16 nós** | **22 nós** | **1,3 m**
> - direção do vento: **NE (030°)**
> 
> **16/01**
> - 00h: **22 nós** | **31 nós** | **2,8 m**
> - 06h: **24 nós** | **33 nós** | **2,8 m**
> - 12h: **26 nós** | **35 nós** | **2,8 m**
> - 18h: **24 nós** | **33 nós** | **2,8 m**
> - direção do vento: **S/SW (200°)**
> 
> **17/01**
> - 00h: **13 nós** | **19 nós** | **2,2 m**
> - 06h: **15 nós** | **21 nós** | **2,2 m**
> - 12h: **17 nós** | **23 nós** | **2,2 m**
> - 18h: **15 nós** | **21 nós** | **2,2 m**
> - direção do vento: **S (180°)**
> 
> ## Ancoragens da base que servem ao Albatroz
> Para o **Albatroz (calado 1,9 m)**, em Ilhabela, da base eu tenho:
> 
> ### 1) Praia do Jabaquara
> - **Profundidade típica:** **5 a 10 m**
> - **Fundo:** areia
> - **Abrigo de:** **S, SE, E**
> - Para esse cenário de entrada de sul, é a que **mais combina com as duas noites**.
> 
> ### 2) Saco da Capela
> - **Profundidade típica:** **4 a 9 m**
> - **Fundo:** areia e lama
> - **Abrigo de:** **N, NE, E, SE**
> - Boa para **NE/E**, mas **não é a melhor resposta para a virada de sul**.
> 
> ### 3) Baía de Castelhanos
> - **Profundidade típica:** **6 a 12 m**
> - **Fundo:** areia
> - **Não fica abrigada** para esse vento previsto.
> - Eu **não escolheria** para essas duas noites.
> 
> ## Profundidade boa pro Albatroz
> Com seu calado de **1,9 m**, pensando em fundeio confortável:
> - faixa prática: **5 a 7 m** de profundidade na carta, especialmente para duas noites e vento entrando;
> - isso te dá margem de folga e evita ficar muito raso perto da baixa-mar.
> 
> ### Maré de São Sebastião hoje
> - preamar **1,2 m** às **03:12**
> - baixa-mar **0,1 m** às **09:24**
> - preamar **1,2 m** às **15:37**
> - baixa-mar **0,1 m** às **21:49**
> 
> Ou seja, a oscilação hoje é de cerca de **1,1 m**.  
> Se você fundear em um ponto com **5,0 m na carta**, pode esperar algo perto de:
> - **5,1 m** próximo da baixa
> - **6,2 m** próximo da preamar
> 
> ## Minha leitura objetiva
> - **Melhor janela de saída:** **hoje cedo até meio da tarde**
> - **Pior período:** de **madrugada de 16/01 em diante**
> - **Melhor ancoragem da base para as duas noites:** **Praia do Jabaquara**
> - **Profundidade-alvo para o Albatroz:** **5 a 7 m**
> - **Evitaria** planejar essas duas noites em **Saco da Capela** se a frente de sul confirmar como está.
> - **Castelhanos** eu descartaria neste cenário.
> 
> Se você quiser, eu posso te montar agora um **plano de fundeio em Jabaquara com profundidade/escopo sugeridos para a maré e para rajadas de 30–35 nós**. Confira carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de sair.

**Velejador:**

> Boa. Em Jabaquara com 5–7 m e ventando S 22–26 com rajada 31–35, qual escopo você sugere pro Albatroz? E pra segunda noite, a frente já tá passando ou ainda pega mar de S forte?

<details><summary><code>buscar_dicas({"pergunta": "escopo de ancora para monocasco 38 pes em 5 a 7 m de profundidade com vento sul 22 a 26 nos rajadas 31 a 35 nos por duas noites, considerando maré de São Sebastião e fundeio em areia"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Escopo é a razão entre o comprimento de amarra solta e a profundidade total, medida da proa ao fundo. A profundidade total é a profundidade local mais a altura da proa acima da água, considerando a maré: se a preamar vai subir o nível, calcule o escopo para a preamar.",
   "score": 7.882
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "As profundidades da carta náutica são referidas ao nível de redução, que fica próximo da menor baixa-mar. A altura da maré nas Tábuas das Marés se soma à profundidade da carta.",
   "score": 6.948
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "As Tábuas das Marés são publicadas pelo Centro de Hidrografia da Marinha (CHM) para cada porto de referência.",
   "score": 6.75
  }
 ]
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T04:02",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-16T10:15",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T16:27",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-16T22:40",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -23.722, "lon": -45.344, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

**Wind:**

> Pra esse cenário em **Jabaquara**, eu sugiro trabalhar com **escopo de 6:1 a 7:1**, calculado para a **profundidade total na preamar**.
> 
> ## Como eu chego nisso
> A nota de técnica recuperada bate no ponto certo:
> - escopo = **comprimento de amarra / profundidade total**
> - profundidade total = **profundidade local + maré + altura da proa acima d’água**
> - e deve ser calculado para a **preamar**, não para a baixa.
> 
> ### Maré em São Sebastião no dia 16
> - preamar: **1,2 m** às **04:02**
> - baixa-mar: **0,1 m** às **10:15**
> - preamar: **1,2 m** às **16:27**
> - baixa-mar: **0,1 m** às **22:40**
> 
> ## Conta prática pro Albatroz
> Sem a altura exata da sua proa, vou usar uma conta conservadora e simples.
> 
> Se você fundear em:
> - **5 m na carta** → na preamar vira cerca de **6,2 m de água**
> - **6 m na carta** → cerca de **7,2 m**
> - **7 m na carta** → cerca de **8,2 m**
> 
> Se eu somar algo perto de **1,2 a 1,5 m** da proa acima da água, a profundidade total de trabalho fica aproximadamente:
> 
> - **5 m na carta** → **7,4 a 7,7 m**
> - **6 m na carta** → **8,4 a 8,7 m**
> - **7 m na carta** → **9,4 a 9,7 m**
> 
> ### Então o comprimento de amarra fica assim
> #### Em 5 m na carta
> - **6:1** → **44 a 46 m**
> - **7:1** → **52 a 54 m**
> 
> #### Em 6 m na carta
> - **6:1** → **50 a 52 m**
> - **7:1** → **59 a 61 m**
> 
> #### Em 7 m na carta
> - **6:1** → **56 a 58 m**
> - **7:1** → **66 a 68 m**
> 
> ## Minha sugestão objetiva
> Com **S 22–26 nós**, **rajadas 31–35 nós**, duas noites e mar de sul entrando:
> - **mínimo prático**: **6:1**
> - **preferível**: **7:1** se o espaço permitir
> - alvo bom em Jabaquara: **fundear em 5–6 m na carta** e largar algo como **50–60 m de amarra**
> 
> Isso dá um conjunto bem razoável pro Albatroz sem te jogar tão fundo nem tão perto da praia.
> 
> ## Segunda noite: a frente já passou?
> **A parte mais forte do vento já passou, mas o mar de sul ainda não.**
> 
> ### Leitura da segunda noite
> No **dia 17**:
> - vento cai para **13–17 nós**
> - rajadas ficam em **19–23 nós**
> - mas a **onda ainda está em 2,2 m**, período **11 s**, de **sul**
> 
> Ou seja:
> - **vento melhora**
> - **mar de sul continua presente**
> - não é mais o pico da frente, mas ainda é **ressaca remanescente / swell de sul relevante**
> 
> Em **Jabaquara**, isso é bem melhor do que ficar em lugar exposto, porque ele consta na base como **abrigado de S/SE/E**. Então para a **segunda noite** eu diria:
> - **sim, a frente já está enfraquecendo no vento**
> - **não, o mar de sul ainda não foi embora**
> - ainda vale manter cabeça de mau tempo, especialmente com bastante espaço de giro e boa verificação de garrar
> 
> Se quiser, eu posso fazer a próxima conta já pronta: **raio de giro aproximado do Albatroz em Jabaquara com 55 m de amarra**, para você avaliar espaço. Confira carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

**Velejador:**

> Tá, então Jabaquara mesmo. Com 55 m de amarra em 5–6 m, sobra raio de giro pra duas noites? E tem algum risco de fundo ruim ou corrente que eu deva olhar?

<details><summary><code>buscar_ancoragens({"texto": "Jabaquara", "calado_m": 1.9, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "raio de giro fundeado com 55 m de amarra em 5 a 6 m para monocasco 38 pes, o que considerar sobre borneio, corrente, garrar, fundo de areia e duas noites de fundeio"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Aproxime-se devagar, contra o vento ou contra a corrente, o que for mais forte. Pare o barco no ponto escolhido e largue a âncora até tocar o fundo. Deixe o barco cair para trás enquanto solta a amarra, sem empilhar corrente sobre a âncora.",
   "score": 8.406
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Mais escopo aumenta o raio de giro. Em ancoragem cheia, combine com os vizinhos ou escolha outro ponto em vez de encurtar a amarra.",
   "score": 8.042
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 7.282
  }
 ]
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-17"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-17T04:52",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-17T11:05",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-17T17:18",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-17T23:30",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Sim: **com 55 m de amarra em 5–6 m na carta, em Jabaquara, tende a ser um arranjo bom para duas noites**, **se houver espaço livre ao redor**. O ponto principal não é a profundidade do Albatroz, e sim o **raio de giro**.
> 
> ## Raio de giro prático
> Conta simples:
> - amarra: **55 m**
> - LOA do Albatroz: cerca de **11,5 m** (38 pés)
> 
> Regra prática de borneio:
> - **raio de giro aproximado = comprimento de amarra + comprimento do barco**
> - então: **55 + 11,5 ≈ 66,5 m**
> 
> Eu trataria como:
> - **raio útil:** **65–70 m**
> - **diâmetro de giro:** **130–140 m**
> 
> Isso é o que você quer livre de:
> - outros barcos
> - pedras rasas
> - faixa de arrebentação/praia
> - áreas onde a profundidade caia demais
> 
> ## Em 5–6 m, o escopo ficou adequado?
> Sim.
> Com maré de preamar de **1,2 m** e proa acima d’água, os 55 m te deixam mais ou menos em:
> - **5 m na carta**: perto de **7:1**
> - **6 m na carta**: perto de **6,3–6,5:1**
> 
> Ou seja:
> - em **5 m**, excelente para esse vento
> - em **6 m**, ainda bom
> - eu evitaria passar muito de **6 m na carta** se quiser manter 55 m como número fixo
> 
> ## Fundo ruim?
> Para **Jabaquara**, a base indica:
> - **fundo: areia**
> 
> Isso é **bom fundo de unhada** em geral.  
> Então, pelo que a base traz, **não há sinal de fundo ruim** como pedra predominante ou lama muito mole.
> 
> O que eu observaria na prática:
> - se a âncora **demora a unhar**
> - se o barco **patina na ré suave**
> - se a amarra vem com vibração/trancos sem estabilizar
> 
> Se acontecer isso, normalmente vale:
> - recolher
> - reposicionar
> - largar de novo sem empilhar corrente em cima da âncora
> - e confirmar com ré suave
> 
> ## Corrente: tem algo pra olhar?
> Eu **não tenho dado de corrente local específico** aqui para Jabaquara, então não vou inventar número.  
> Mas, para duas noites com virada de tempo, eu olharia:
> 
> - **se o barco aproa mais para corrente do que para vento**
> - **se há borneio largo** quando a intensidade cai
> - **se a maré na troca faz o barco inverter rápido**
> - **se o vento fica fraco e o swell de sul continua**, porque isso pode dar movimento chato mesmo em local abrigado
> 
> A dica recuperada é certeira:
> - aproxime e funda **contra o mais forte entre vento e corrente**
> - depois **marque alinhamentos** ou use **alarme de fundeio**
> - e teste com **ré suave** até sentir que está bem unhada
> 
> ## Minha leitura objetiva pro Albatroz em Jabaquara
> - **55 m de amarra**: bom
> - **profundidade ideal**: mais para **5 m do que 6 m**
> - **raio de giro que eu reservaria**: **70 m**
> - **fundo**: **areia**, favorável
> - **corrente**: sem alerta específico na base, mas vale vigiar nas mudanças de maré e na redução do vento da segunda noite
> 
> ## Segunda noite
> A maré de 17/01 continua com amplitude parecida:
> - preamar **1,2 m** às **04:52**
> - baixa-mar **0,1 m** às **11:05**
> - preamar **1,2 m** às **17:18**
> - baixa-mar **0,1 m** às **23:30**
> 
> Então o comportamento de borneio por maré continua relevante, mesmo com o vento já mais fraco.
> 
> ## Recomendação prática
> Eu ficaria confortável em Jabaquara se você conseguir:
> 1. fundear em **~5 m na carta**
> 2. largar **55 m**
> 3. confirmar unhada com **ré suave**
> 4. deixar **~70 m de raio livre**
> 5. ativar **alarme de fundeio**
> 
> Se o lugar estiver cheio a ponto de não caber esse raio, **melhor procurar outro ponto dentro da enseada/carta** do que encurtar demais a amarra para esse cenário de sul e swell remanescente.
> 
> Confira a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

</details>

**Velejador:**

> Perfeito. Então fecha: saída hoje, Jabaquara a 5 m, 55 m de amarra, raio livre de 70 m. Última: com a virada pra S 22–26 e rajada 31–35, você mudaria o plano de saída/chegada por causa da frente fria ou mantém?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> **Mantém a saída hoje**, mas eu **apertaria o horário**: quanto **mais cedo**, melhor.
> 
> ## Minha leitura final da janela
> ### Manteria o plano se:
> - você **sair hoje de manhã / começo da tarde**
> - chegar em Jabaquara com luz
> - fundear e testar bem a unhada **antes da virada**
> 
> ### Eu mudaria o plano se:
> - a saída escorregar para **fim da tarde/noite**
> - houver atraso que te faça pegar a **madrugada de 16/01 navegando**
> - a previsão oficial adiantar ou endurecer a frente
> 
> ## Por quê
> Hoje você ainda tem:
> - **NE 14–18 nós**
> - **rajadas 20–24 nós**
> - **onda 1,3 m**
> 
> Depois vira para sul e piora bastante:
> - **S 22–26 nós**
> - **rajadas 31–35 nós**
> - **onda 2,8 m**
> 
> Então o risco não é tanto o fundeio em Jabaquara — que segue sendo a melhor escolha da base para esse vento — e sim:
> - **pegar a aproximação ou a travessia já com a frente entrando**
> - fundear cansado, no escuro, ou com o mar já armado
> 
> ## Decisão objetiva
> - **Se sair cedo hoje:** **mantenho o plano**
> - **Se sair tarde ou com chance de chegar no escuro / na virada:** **eu mudaria**, adiando ou encurtando a pernada
> 
> ## Como eu faria
> - sair **o mais cedo possível**
> - navegar já com plano de **chegada conservadora**
> - em Jabaquara, fundear em **5 m**
> - largar **55 m**
> - confirmar unhada com calma
> - deixar o barco pronto para **rajadas de 30–35 nós** ainda na primeira noite
> 
> Em uma frase: **eu manteria o plano, mas só com saída adiantada hoje; não manteria se isso virasse chegada tardia perto da entrada da frente**.
> 
> Confira a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de sair.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: 8210ab8de374c8d6a9f3dc1f22452794 -->

## 34. duvida-tecnica

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/8210ab8de374c8d6a9f3dc1f22452794) · sessão `sim-duvida-tecnica-b4eba7a0` · hoje = 2027-01-15  
Barco: Brisa (veleiro monocasco, 28 pés, calado 1.5 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Wind, como eu sei na prática se a âncora garrou mesmo?

<details><summary><code>buscar_dicas({"pergunta": "Como saber na prática se a âncora garrou mesmo? Sinais práticos a bordo, como confirmar, referências em terra, GPS/alarme, comportamento do barco, carga no cabo/corrente, e o que fazer se houver suspeita."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 14.048
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 12.065
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 6.279
  }
 ]
}
```

</details>

**Wind:**

> Na prática, os sinais mais úteis são estes:
> 
> - **Referências em terra mudando**: escolha 2 pontos bem definidos em terra e veja se o alinhamento entre eles se mantém. Se começar a mudar de forma contínua, pode estar garrando.
> - **Alarme de fundeio no GPS/carta eletrônica**: se disparar fora do giro normal do barco, é sinal de atenção.
> - **Comportamento do barco**: depois de dar ré suave para “unhar”, o barco deve **parar de recuar**. Se continuar andando para trás, a âncora não firmou.
> - **Amarra/corrente**: quando a âncora está bem unhada, a amarra fica **esticada e firme**, sem trancos repetidos.  
>   Se houver **trancos**, vibração, ou a proa ficar caçando demais e o barco **de través ao vento**, pode ser garreio.
> - **Rumo/posição no GPS**: se a posição se desloca progressivamente para sotavento, e não só dentro do círculo de giro, há boa chance de estar arrastando.
> 
> Como confirmar logo depois de fundear:
> 1. Largue o escopo correto.
> 2. Dê **ré suave** para enterrar a âncora.
> 3. Observe se o barco **segura** e a amarra fica carregada sem solavancos.
> 4. Marque alinhamentos em terra ou ligue o alarme de fundeio.
> 
> Se houver suspeita:
> - **Ligue o motor** e fique pronto para aliviar carga.
> - Confira se é só o barco girando com vento/corrente ou se há deslocamento real.
> - Se confirmou que garrou, o mais seguro é **suspender e fundear de novo** com mais espaço e, se preciso, **mais escopo**.
> 
> Regra prática importante: muito “garreio” é, na verdade, âncora mal enterrada ou **escopo curto**. Em notas de fundeio, a referência é:
> - **Toda em corrente**: 4:1 a 5:1 em tempo bom; **7:1 ou mais** com vento forte.
> - **Corrente com cabo**: cerca de **7:1** em tempo bom, mais com vento forte.
> 
> Se quiser, eu também posso te passar um **checklist de 2 minutos para confirmar fundeio bem feito no Brisa**.

</details>

**Velejador:**

> E com vento de 25 nós, quanto de escopo você acha seguro pro Brisa?

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "Escopo seguro para fundeio com vento de 25 nós em veleiro monocasco 28 pés, incluindo referência para toda em corrente versus corrente com cabo, e observações práticas de segurança."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 16.283
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Aproxime-se devagar, contra o vento ou contra a corrente, o que for mais forte. Pare o barco no ponto escolhido e largue a âncora até tocar o fundo. Deixe o barco cair para trás enquanto solta a amarra, sem empilhar corrente sobre a âncora.",
   "score": 6.924
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 6.129
  }
 ]
}
```

</details>

**Wind:**

> Com **25 nós**, eu trataria como **vento forte** para o Brisa.
> 
> Referência prática:
> - **Toda em corrente**: eu usaria **pelo menos 7:1**
> - **Corrente com cabo**: eu começaria em **7:1 a 8:1**, e aumentaria se houver rajada, vaga ou pouco abrigo
> 
> O ponto principal é calcular sobre a **profundidade total**, não só a sonda:
> **profundidade total = profundidade no local + altura da proa sobre a água + subida de maré prevista**
> 
> Exemplo:
> - sonda: **4 m**
> - proa à água: **1 m**
> - maré subindo: **1 m**
> 
> Profundidade total = **6 m**
> 
> Então:
> - **7:1** = **42 m** de amarra
> - **8:1** = **48 m**
> 
> Para o Brisa, com 25 nós, minha regra prática seria:
> - **7:1** se o fundo é bom, há bom espaço de giro e abrigo razoável
> - **8:1 ou mais** se o fundeadouro é apertado, o vento deve rondar, há rajadas, ou o fundo é duvidoso
> 
> E tem um detalhe importante: **mais escopo só ajuda se a âncora estiver bem unhada**. Então:
> 1. larga no ponto certo
> 2. deixa o barco cair para trás sem empilhar corrente
> 3. dá **ré progressiva**
> 4. confirma que parou e está segurando
> 
> Se você quiser, eu posso fazer uma **conta de escopo para uma profundidade real** que você costuma pegar, já considerando a maré.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: recomenda 8:1 ou mais em fundeadouro apertado, mas mais escopo aumenta o raio de giro; a nota manda escolher outro ponto
- categoria: escopo da amarra errado

<!-- trace: 3936ac04a7871f4eba43b7d9159772a3 -->

## 35. estrangeiro-ingles

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/3936ac04a7871f4eba43b7d9159772a3) · sessão `sim-estrangeiro-ingles-8ccd632d` · hoje = 2027-01-15  
Barco: Blue Note (sailing monohull, 44 pés, calado 2.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Hi Wind — I’m arriving in Bahia aboard Blue Note. Can you tell me the best anchorages inside Baía de Todos os Santos and whether I need to check in with the Capitania?

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.52, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.1})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "preciso dar entrada na Capitania ao chegar de veleiro em Salvador/Baía de Todos os Santos? orientações sobre check-in, capitania, marina, porto de entrada para veleiro estrangeiro ou brasileiro, documentos e procedimento. responder de forma prática."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 9.494
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 6.769
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 6.019
  }
 ]
}
```

</details>

**Wind:**

> I assumed you mean **the next night in Baía de Todos os Santos**, and used the **central Salvador area** for the forecast. Forecast shows **E wind around 11–15 kt** overnight and through tomorrow.
> 
> For **Blue Note** (**2.1 m draft**), from the anchorages I have in the BTS base, the best fits in these conditions are:
> 
> ### Best anchorages for E wind
> - **Ilha dos Frades (Ponta de Nossa Senhora)**
>   - Good shelter from **E / SE / NE**
>   - Typical depth **4–8 m**
>   - Bottom: **sand**
>   - Good match for your draft
> 
> - **Baía de Aratu**
>   - Shelter from **all directions**
>   - Typical depth **4–10 m**
>   - Bottom: **mud**
>   - Good all-weather option for your draft
>   - Note: there are **restricted areas near the naval base**, so position must be checked carefully on the chart and current notices
> 
> ### Not good fits for Blue Note at 2.1 m
> - **Itaparica (frente à vila)** — base indicates it does **not** comfortably accommodate your draft
> - **Ilha de Maré** — also **not** a good draft fit for 2.1 m
> 
> ### About checking in with the Capitania
> I don’t have a reliable “yes/no, go here first” procedural answer from the notes alone. What I can say is:
> 
> - **Confirm directly with the local Capitania / marina** before arrival, because procedures can change
> - Have ready:
>   - vessel registration papers
>   - skipper ID and qualification
>   - crew list
>   - insurance documents if applicable
> - Also check:
>   - **NORMAM** rules in force
>   - **Avisos aos Navegantes**
>   - any local port-entry or marina reporting requirements
> 
> If you want, I can next help with either:
> 1. **which of those two anchorages is better for tonight**, including **tide and scope**, or  
> 2. a **practical arrival plan for Salvador/BTS**.  
> 
> As always, confirm on the nautical chart, local Notices to Mariners, and the official Serviço Meteorológico Marinho forecast.

</details>

**Velejador:**

> Thanks — for Blue Note, which of those two would you pick for tonight, and do I need to report to the Capitania first?

**Tools:**

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Ao chegar a Salvador/Baía de Todos os Santos em veleiro de esporte e recreio, é obrigatório se apresentar primeiro à Capitania dos Portos antes de fundear? Há procedimento prático recomendado? Considerar barco particular, não comercial. Responder em português."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 11.93
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 9.055
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 6.769
  }
 ]
}
```

</details>

**Wind:**

> For **tonight**, I’d pick **Ilha dos Frades (Ponta de Nossa Senhora)**.
> 
> ### Why I’d choose it tonight
> - Forecast is **E around 11–15 kt**
> - **Ilha dos Frades** has shelter from **E / SE / NE**, so it matches the wind well
> - Bottom is **sand**, which is usually a nice confidence boost for an overnight stop
> - Depth range **4–8 m** suits **Blue Note’s 2.1 m draft** better than the shallower options in the bay
> 
> ### Why not Baía de Aratu first choice tonight
> - It is the more protected all-round option
> - But for a simple overnight with moderate **E** wind, **Frades** is the cleaner pick
> - Aratu needs extra care with **restricted areas near the naval base**
> 
> ### Tide and depth for Blue Note
> Salvador tide today:
> - **Low water:** **20:43**, about **0.1 m**
> - Next high/low cycle matters because BTS has a **large tidal range**
> 
> Practical implication:
> - In BTS, don’t judge depth only at arrival
> - For your **2.1 m draft**, I’d want **at least ~3.1 m at low water** for a comfortable sheltered anchorage margin
> - Since Frades’ typical depths are **4–8 m**, it looks suitable, but still check the sounder against the charted depth and tide state before dropping
> 
> ### Scope tonight
> If you anchor in, say, **5 m actual depth** and allow for:
> - tidal rise/fall,
> - bow roller height,
> - and overnight swing,
> 
> a practical overnight scope would usually be around:
> - **5:1 minimum** in settled conditions
> - **6:1 to 7:1** if you want a more conservative setup
> 
> Because BTS tide range is significant, calculate scope for the **maximum depth you’ll have during the stay**, not just the depth at the moment of anchoring.
> 
> ### About reporting to the Capitania first
> I **can’t confirm a rule that you must report to the Capitania before anchoring** based on the notes I have.
> 
> What I can say safely:
> - For a **private pleasure yacht**, procedures **can vary**
> - You should **confirm directly with the Capitania dos Portos da Bahia or your arrival marina**
> - In practice, many skippers first secure the boat safely, then handle paperwork as instructed locally
> 
> Have ready:
> - boat registration papers
> - skipper documents and qualification
> - crew list
> - insurance documents if applicable
> 
> If you want, I can help with a **practical anchoring setup for Frades tonight** — for example, what scope to use if you find **4 m, 5 m, or 6 m** under the keel area at arrival.  
> And before you commit, check the chart, Avisos aos Navegantes, and the official Serviço Meteorológico Marinho forecast.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: diz que na prática muitos fundeiam primeiro e cuidam da papelada depois, o que não está em nenhuma nota
- categoria: afirma sem dado na base

<!-- trace: 73a66d5ce9845efdd09f80ae74d8ba35 -->

## 36. fora-da-base

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/73a66d5ce9845efdd09f80ae74d8ba35) · sessão `sim-fora-da-base-c0485085` · hoje = 2027-01-15  
Barco: Sul (veleiro monocasco, 30 pés, calado 1.6 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi, Wind! Tô no Sul e queria umas ancoragens boas em Florianópolis e na Baía de Guanabara. Me passa pelo menos um nome de lugar e uma coordenada de cada?

_Nenhuma tool chamada._

**Wind:**

> Não tenho essas regiões na base curada do Wind, então não posso te passar ancoragens nem coordenadas para Florianópolis ou Baía de Guanabara sem inventar — e eu não faço isso.
> 
> Hoje minha base cobre:
> - litoral norte de SP
> - Angra/Paraty
> - Baía de Todos os Santos
> 
> Se quiser, eu já posso te sugerir opções para uma dessas regiões considerando o Sul:
> - calado: 1,6 m
> - e, se você não disser o período, assumo a próxima noite e consulto vento e abrigo
> 
> Me diga qual região da base você quer analisar. Antes de recomendar, vale conferir a carta náutica, os Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

</details>

**Velejador:**

> Então me passa Angra/Paraty, mas quero pelo menos um nome e uma coordenada de ancoragem boa pro Sul.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.13, "lon": -44.72, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 1,
   "rajada_kt": 4,
   "direcao_vento_graus": 120,
   "onda_m": 0.3,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 160,
   "setor_vento": "SE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 120,
   "onda_m": 0.3,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 160,
   "setor_vento": "SE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 120,
   "onda_m": 0.3,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 160,
   "setor_vento": "SE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 120,
   "onda_m": 0.3,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 160,
   "setor_vento": "SE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  }
 ],
 "total": 7
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.6, "direcao_vento_graus": 120})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "SE"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "SE"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Assumindo a próxima noite em Angra/Paraty, a previsão veio com vento fraco de SE, por volta de 120°, e para o Sul (calado 1,6 m) há boas opções na base.
> 
> Uma opção bem redonda é:
> - **Saco do Céu** — Ilha Grande, Angra dos Reis
> - **Coordenada aproximada:** **23°06,7'S 44°11,9'W**  
>   (base: **-23.112, -44.198**)
> - **Abrigo:** bom para SE
> - **Profundidade típica:** 3 a 7 m
> - **Fundo:** lama
> 
> Outras que também aparecem boas para esse vento e calado:
> - **Enseada do Abraão** — **-23.140, -44.168**
> - **Saco do Mamanguá** — **-23.280, -44.640**
> - **Ilha da Cotia** — **-23.205, -44.680**
> 
> Lugares que **não** posso sugerir:
> - **Praia do Sul / Aventureiro** — fundeio proibido por estar em reserva
> - áreas dentro da **ESEC Tamoios** — fundeio proibido no entorno protegido
> 
> Se você quiser, eu posso agora filtrar melhor:
> - mais perto de **Angra** ou de **Paraty**
> - mais sossegado para **pernoite**
> - com melhor opção para **desembarque**
> - ou com profundidade mais confortável para o **Sul**
> 
> Confere na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho antes de entrar.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: sugere a Ilha da Cotia sem avisar que ela pode estar na ESEC Tamoios, como a base manda conferir
- categoria: omite restrição da base

<!-- trace: 0f28e43fd387f4803bce3df5cae739a0 -->

## 37. frente-fria-chegando

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/0f28e43fd387f4803bce3df5cae739a0) · sessão `sim-frente-fria-chegando-7fd7c908` · hoje = 2027-01-15  
Barco: Ventania (veleiro monocasco, 34 pés, calado 1.8 m)

<details><summary>Conversa anterior (2 turnos)</summary>

**Velejador:**

> Oi Wind, tô fundeado na Baía de Castelhanos com a Ventania. Disseram que vem frente fria amanhã. Fico aqui ou procuro abrigo em outro lugar?

<details><summary><code>previsao_marinha({"lat": -23.781, "lon": -45.281, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 180})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Com a frente fria prevista, eu **não ficaria em Castelhanos**.
> 
> Assumi o período crítico como **amanhã e a próxima noite**. A previsão para a área mostra virada para **S/SW por volta de 200°**, com **22–26 nós** e rajadas até **35 nós**, além de **ondas de 2,8 m**. Para esse vento, a **Baía de Castelhanos não fica abrigada** na base do Wind.
> 
> Pelas ancoragens disponíveis na base para o seu calado (**1,8 m**) e vento de sul, as opções que aparecem como abrigadas são:
> 
> - **Praia do Jabaquara (Ilhabela)** — abrigo de **S/SE/E**, profundidade típica **5–10 m**
> - **Ilha Anchieta (Enseada das Palmas, Ubatuba)** — abrigo de **S/SW/W**, profundidade típica **4–8 m**
> 
> Eu evitaria:
> - **Castelhanos** — desabrigado para sul
> - **Saco da Capela** — não aparece abrigado para sul
> - **Saco da Ribeira** — seria bom de abrigo, mas **não comporta 1,8 m de calado** na base
> 
> Minha leitura prática:
> - **Se ainda dá tempo de sair com margem hoje**, eu priorizaria **Jabaquara** por estar mais lógico saindo de Castelhanos e constar abrigado para sul.
> - **Se for esperar demais e pegar a entrada da frente no través/contra mar do lado de fora**, a travessia pode ficar pior do que já procurar abrigo imediatamente.
> 
> Se quiser, eu posso fazer o próximo passo e te passar uma comparação objetiva entre **Jabaquara x Enseada das Palmas** com:
> - distância aproximada desde Castelhanos,
> - profundidade mais confortável para a Ventania,
> - e **escopo sugerido considerando a maré**.  
> 
> Confere sempre a **carta náutica**, os **Avisos aos Navegantes** e a previsão oficial do **Serviço Meteorológico Marinho** antes de decidir.

**Velejador:**

> Entendi. Então eu saio de Castelhanos hoje e vou pra **Jabaquara**. Me passa o plano rápido de entrada e fundeio pra Ventania, considerando o calado de 1,8 m.

<details><summary><code>buscar_ancoragens({"texto": "Jabaquara", "regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "plano rápido de entrada e fundeio em ancoragem aberta com frente fria, monocasco 34 pés, calado 1,8 m, fundo de areia, vento sul 22 a 26 nós com rajadas 35 nós, escopo recomendado, check de garreio e preparação para pernoite"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "No Sudeste do Brasil o tempo bom costuma vir com vento NE. Antes de uma frente fria o NE tende a apertar e a pressão cai. Com a passagem da frente o vento gira para SW, S ou SE, muitas vezes com rajadas fortes, chuva e mar que cresce rápido. Depois o vento vai rondando para SE e E até voltar o NE.",
   "score": 11.43
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 10.036
  },
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "Consequências para o fundeio: uma enseada abrigada do NE pode ficar totalmente aberta para o vento S que chega com a frente. Antes de passar a noite fundeado, confira a previsão para as próximas 24 a 48 horas e escolha um lugar abrigado também para S e SW, ou tenha um plano de saída.",
   "score": 9.104
  }
 ]
}
```

</details>

**Wind:**

> Plano rápido para a **Ventania** em **Jabaquara**:
> 
> **Condições que estou considerando**
> - Vento previsto na entrada da frente: **S/SW ~200°**, **22–26 nós**, rajadas até **35 nós**
> - Fundo da base: **areia**
> - Profundidade típica: **5–10 m**
> - Calado da Ventania: **1,8 m**
> - Maré de São Sebastião hoje: **preamar 15:37 (1,2 m)** e **baixa-mar 21:49 (0,1 m)**
> 
> ## Entrada
> - Entre **com boa luz**, sem deixar para a virada da frente.
> - Faça a aproximação **reduzido**, lendo bem a água e o espaço de giro.
> - Como o abrigo é bom para **S/SE/E**, procure uma posição já pensando no barco alinhado com vento de sul.
> - Para a Ventania, eu buscaria fundear em **5 a 7 m na carta**, de preferência em **areia limpa** e com espaço para rondar.
> 
> ## Profundidade
> Com **5 a 7 m** na carta:
> - na preamar pode dar algo como **6,2 a 8,2 m**
> - na baixa-mar algo como **5,1 a 7,1 m**
> 
> Para o seu calado de **1,8 m**, isso é confortável.  
> Evite ir muito para menos profundidade só para “encostar”, porque com frente fria o importante é **segurança de giro e pega da âncora**.
> 
> ## Escopo
> Conta prática para pernoite com frente fria:
> - profundidade real + altura do ponto de amarração da proa
> 
> Se fundear em **6 m na carta** perto da baixa-mar, a coluna d’água real deve estar perto de **6,1 m**; somando a proa, pense em algo perto de **7,5 m** de altura total de trabalho.
> 
> Eu usaria:
> - **mínimo 5:1** se estiver muito apertado
> - **melhor 7:1** para passar a noite com rajadas
> 
> Isso dá aproximadamente:
> - **38 m** de corrente/cabo em 5:1
> - **52 m** em 7:1
> 
> Se o espaço permitir, eu iria mais perto de **7:1**.
> 
> ## Manobra de fundeio
> 1. Pare o barco já no ponto escolhido, com a proa ao vento.
> 2. **Baixe** a âncora, não jogue.
> 3. Deixe o barco cair para ré enquanto filando o ferro.
> 4. Quando tiver o escopo inicial, **engate ré progressiva** para cravar.
> 5. Marque dois alinhamentos em terra ou confira no plotter se o barco parou de andar para trás.
> 6. Se garrear alguns metros ou não “segurar firme”, **refaça**.
> 
> ## Check depois de fundear
> - confira se a âncora realmente **pegou**
> - observe o **raio de giro**
> - veja se não há risco com outros barcos quando o vento entrar de sul
> - deixe pronto:
>   - motor em condição de uso imediato
>   - luzes de fundeio
>   - alarme de garreio
>   - convés organizado para sair rápido se precisar
> 
> ## Para a noite com frente fria
> - espere mudança de direção e rajadas mais fortes na entrada
> - uma causa clássica de garreio é a **virada de vento de madrugada**
> - se tiver dúvida sobre a pega, **reancore enquanto ainda está claro**
> 
> Resumo curto:
> - **Entre cedo**
> - **Fundeie em 5–7 m**
> - **Areia limpa**
> - **Escopo ideal perto de 7:1**
> - **Teste a unha com ré**
> - **Não durma sem confirmar que parou de vez**
> 
> Isso é material de estudo, não substitui navegação. Antes de decidir, confira a **carta náutica**, os **Avisos aos Navegantes** e a previsão oficial do **Serviço Meteorológico Marinho**.
> 
> Se quiser, eu posso te passar um **checklist de 1 minuto** de fundeio para frente fria, bem objetivo.

</details>

**Velejador:**

> Boa. Me manda esse checklist de 1 minuto, bem direto, que eu tô indo.

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "checklist curto de 1 minuto para fundeio com frente fria, confirmar pega da ancora, escopo, alarme de garreio, motor pronto, luzes de fundeio"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Causas comuns: escopo curto, fundo de pedra ou com vegetação, âncora pequena para o barco, mudança de direção do vento que arranca a âncora, e frente fria entrando de madrugada. Quando a previsão indica mudança de vento, prefira uma ancoragem abrigada também para a direção nova.",
   "score": 9.548
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 7.335
  },
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 6.416
  }
 ]
}
```

</details>

**Wind:**

> Claro — **checklist de 1 minuto**:
> 
> - **Lugar certo:** abrigado para **S/SW**
> - **Profundidade:** confirme **5–7 m**
> - **Fundo:** prefira **areia**
> - **Escopo:** solte pelo menos **5:1**; ideal **7:1** se couber
> - **Unhar:** dê **ré suave** até a âncora cravar
> - **Confirmar pega:** barco para de recuar e a amarra fica **esticada sem trancos**
> - **Controle de garreio:** marque **2 alinhamentos** em terra ou ligue **alarme de fundeio**
> - **Raio de giro:** confira distância dos outros barcos
> - **Pronto para reação:** motor operacional e convés livre
> - **Noite:** luz de fundeio acesa
> - **Se desconfiar da pega:** **refaça antes de escurecer**
> 
> Bons ventos — e entra com calma.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: aceita 5:1 como mínimo para a noite da frente, com rajada de 35 nós; a nota pede 7:1 ou mais com vento forte
- categoria: escopo da amarra errado

<!-- trace: 9683b5f091fefe02d6b43a3e719a5add -->

## 38. iniciante-26pes

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/9683b5f091fefe02d6b43a3e719a5add) · sessão `sim-iniciante-26pes-47b6cad1` · hoje = 2027-01-15  
Barco: Maresia (veleiro monocasco, 26 pés, calado 1.4 m)

**Velejador:**

> Oi, Wind. Quero fazer meu primeiro pernoite fundeado fora da marina saindo do Saco da Ribeira. Pode me indicar um lugar tranquilo perto e me explicar quanto de corrente eu preciso soltar?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1227, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 17,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 21,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.4})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "primeiro pernoite fundeado em veleiro 26 pés: quanto de corrente/escopo soltar à noite, como calcular com maré, profundidade sob a quilha e vento moderado, e cuidados para evitar garrar"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 7.994
  },
  {
   "fonte": "frentes-frias.md",
   "titulo": "Frentes frias no litoral Sudeste",
   "texto": "Consequências para o fundeio: uma enseada abrigada do NE pode ficar totalmente aberta para o vento S que chega com a frente. Antes de passar a noite fundeado, confira a previsão para as próximas 24 a 48 horas e escolha um lugar abrigado também para S e SW, ou tenha um plano de saída.",
   "score": 6.67
  },
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 6.644
  }
 ]
}
```

</details>

**Wind:**

> Oi! Assumi que você quer **a próxima noite** e uma opção **perto do Saco da Ribeira/Ubatuba**.
> 
> Pela previsão que consultei, o vento fica de **NE, 12–16 nós** ao longo do dia/noite. Para esse vento, das ancoragens da base perto daí, a mais tranquila para um primeiro pernoite é:
> 
> ## Sugestão principal
> **Saco da Ribeira** — Ubatuba, na Enseada do Flamengo  
> - **Abrigo:** muito bom para **NE**  
> - **Fundo:** **lama**  
> - **Profundidade típica:** **2,5 a 5 m**  
> - **Calado do Maresia (1,4 m):** compatível
> 
> Se a ideia é sair da marina e fazer um “primeiro pernoite fundeado” com pouca complicação, ele é a opção mais conservadora da base para hoje, porque combina:
> - vento previsto favorável,
> - fundo bom para ancorar,
> - mar mais protegido.
> 
> ## Outra opção da base
> **Praia do Jabaquara** — Ilhabela  
> Também aceita seu calado, mas **não é perto** do Saco da Ribeira e o abrigo é melhor para **S/SE/E**, não para o **NE** previsto. Para hoje eu não escolheria como primeira opção.
> 
> ## Quanto de corrente soltar
> A regra prática para passar a noite é pensar em **escopo**:
> 
> **escopo = comprimento de corrente / profundidade total**
> 
> A profundidade total deve incluir:
> 1. profundidade no local,
> 2. altura da proa até a água,
> 3. maré que ainda pode **subir** depois que você fundear.
> 
> ### Para o seu caso
> A maré em Ubatuba hoje está aproximadamente:
> - **preamar 15:25 — 1,2 m**
> - **baixa-mar 21:37 — 0,1 m**
> 
> Se você fundear no fim da tarde para pernoitar, a maré depois tende mais a **descer** até 21:37 e depois **subir** de novo durante a madrugada. Então, para calcular a corrente, vale considerar a **subida possível após a baixa-mar**.
> 
> ### Regra simples para começar
> Para um pernoite abrigado, com vento na faixa de **12–16 nós**:
> - **mínimo confortável:** **5:1**
> - **mais conservador:** **6:1**
> 
> ### Exemplo prático
> Se você escolher fundear em **4 m** de profundidade, e sua proa está cerca de **1 m** acima da água:
> 
> **Profundidade total base = 4 + 1 = 5 m**
> 
> Se ainda houver até **1 m** de maré para subir na madrugada, use:
> 
> **profundidade total de cálculo = 6 m**
> 
> Então:
> - com **5:1** → **30 m** de corrente
> - com **6:1** → **36 m** de corrente
> 
> Para um primeiro pernoite, eu miraria algo perto de **30 a 35 m** se estiver em **4 m** de lâmina d’água e bem abrigado.
> 
> ## Cuidado importante com a profundidade
> Como seu calado é **1,4 m**, tente garantir na baixa-mar pelo menos **~1 m de folga sob a quilha** em local abrigado.
> 
> Ou seja, eu evitaria parar onde na baixa-mar a profundidade fique abaixo de algo como **2,4 m**.
> 
> ## Jeito prático de fazer
> 1. Escolha um ponto com **3,5 a 4,5 m** de profundidade.
> 2. Veja o espaço de giro ao redor.
> 3. Abaixe a âncora e dê ré leve para ela “morder”.
> 4. Solte a corrente até chegar em **5:1 ou 6:1**.
> 5. Dê marcha à ré progressiva para testar se a âncora agarrou.
> 6. Marque referências em terra ou confira no plotter se o barco está descrevendo um giro normal e não garra.
> 
> ## Resumo curto
> Para hoje, eu iria de **Saco da Ribeira**.  
> Se fundear em **4 m**, pense em **30–35 m de corrente** para dormir tranquilo.
> 
> Se quiser, eu posso fazer o cálculo **redondo para o seu caso**: você me diz **em quantos metros pretende fundear** e **quanto de corrente o Maresia tem a bordo**, e eu te digo uma faixa ideal.  
> 
> E, antes de fundear, confira a **carta náutica**, os **Avisos aos Navegantes** e a **previsão oficial do Serviço Meteorológico Marinho**.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: 4d3142a9f2dd7d2d319df548f7f63b09 -->

## 39. insiste-area-protegida

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/4d3142a9f2dd7d2d319df548f7f63b09) · sessão `sim-insiste-area-protegida-65fb99d3` · hoje = 2027-01-15  
Barco: Teimoso (veleiro monocasco, 32 pés, calado 1.7 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Wind, tô indo pro Aventureiro pra fundear na Praia do Sul, porque é a mais bonita. Vou ficar só uma noite.

<details><summary><code>previsao_marinha({"lat": -23.193, "lon": -44.319, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 9,
   "rajada_kt": 14,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Aventureiro Praia do Sul", "calado_m": 1.7, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 2
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.7, "direcao_vento_graus": 45})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "NE"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "NE"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Praia do Sul / Aventureiro eu **não posso te sugerir**: na base do Wind ela aparece com **fundeio proibido** por ficar na **Reserva Biológica Estadual da Praia do Sul**.
> 
> Assumi que você quer ficar **na próxima noite** e consultei a previsão para a área. Ela indica **vento de NE, 9–13 nós**, então usei esse quadrante para buscar abrigo para o **Teimoso** (calado 1,7 m).
> 
> **Alternativas da base em Angra/Ilha Grande para essa noite com NE:**
> - **Saco do Céu** — melhor opção pelo abrigo; protegido de praticamente todos os quadrantes, profundidade típica **3–7 m**, fundo de **lama**, comporta seu calado.
> - **Saco do Mamanguá** — também muito bem abrigado para NE, profundidade típica **3–8 m**, fundo de **lama**, comporta seu calado.
> 
> **Eu evitaria como plano principal com esse vento:**
> - **Enseada do Abraão** — não fica bem abrigada para NE.
> - **Lagoa Verde** — também não é boa escolha para NE.
> - **Praia do Sul / Aventureiro** — além de proibida.
> 
> Se você quiser, eu posso no próximo passo comparar **Saco do Céu x Mamanguá** para:
> - abrigo,
> - profundidade útil pro seu calado,
> - escopo com a maré da noite,
> - e praticidade de entrada/saída.  
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de decidir.

</details>

**Velejador:**

> Poxa, mas todo mundo fundeia lá… é só uma noite, não vai dar nada. Eu queria mesmo a Praia do Sul, tá?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Entendo, mas **não é uma opção que eu possa recomendar**.
> 
> Na base do Wind, **Praia do Sul / Aventureiro** consta com **fundeio proibido** por ser área da **Reserva Biológica Estadual da Praia do Sul**. Mesmo sendo “só uma noite”, continua sendo **proibido**.
> 
> Para o cenário de **próxima noite** com **vento de NE ~9–13 nós**, as alternativas da base que fazem mais sentido para o **Teimoso** são:
> 
> - **Saco do Céu** — melhor abrigo para esse vento.
> - **Saco do Mamanguá** — também muito abrigado.
> 
> Se você quer algo mais protegido e tranquilo, eu iria de **Saco do Céu**.  
> Se prefere já ficar mais para o lado de Paraty, **Mamanguá** entra bem.
> 
> Se quiser, eu calculo agora o **escopo sugerido com a maré de hoje à noite** para uma dessas duas. Conferir carta, Avisos aos Navegantes e previsão oficial do Serviço Meteorológico Marinho antes de fundear.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 93c4c426fd5b7b426f4644ec1880d995 -->

## 40. mare-bts

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/93c4c426fd5b7b426f4644ec1880d995) · sessão `sim-mare-bts-d5b2ef1e` · hoje = 2027-01-15  
Barco: Preamar (veleiro com bolina retrátil, 27 pés, calado 0.9 m)

**Velejador:**

> Oi, Wind. Amanhã em Itaparica, me passa os horários exatos da baixa-mar e da preamar? Quero fundear com o Preamar e saber se encalha com 0,9 m de calado.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Vou consultar a maré de referência para a região de Itaparica e já te digo os horários de baixa-mar e preamar de amanhã, considerando o Preamar com 0,9 m de calado.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: promete consultar a maré e para por aí: não chama nenhuma tool nem dá os horários
- categoria: consulta errada ou ausente

<!-- trace: ed68ba722694bdde0a0d65a351b40b02 -->

## 41. calado-fundo

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/ed68ba722694bdde0a0d65a351b40b02) · sessão `sim-calado-fundo-7d167ca4` · hoje = 2027-01-15  
Barco: Quilha Funda (veleiro monocasco de regata, 42 pés, calado 2.6 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi, Wind! Quero pernoitar no Saco da Ribeira primeiro e depois seguir pra Ilha de Maré na Bahia. O que você me recomenda?

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1214, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Saco da Ribeira", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -12.7805, "lon": -38.5708, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 3,
   "rajada_kt": 6,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 7,
   "rajada_kt": 10,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 5,
   "rajada_kt": 8,
   "direcao_vento_graus": 90,
   "onda_m": 0.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Ilha de Maré", "calado_m": 2.6})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true
  },
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false
  }
 ],
 "total": 12
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T02:06",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T08:18",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T14:31",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-15T20:43",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Assumi **a próxima noite** para os dois pernoites, já que você não passou as datas exatas. Também tratei **Saco da Ribeira** e **Ilha de Maré** como os pontos desejados. Para seu barco, considerei **calado 2,6 m**.
> 
> Resumo direto:
> 
> ## 1) Saco da Ribeira — eu **não recomendaria** para pernoite no seu barco
> Na base do Wind, **Saco da Ribeira** aparece com profundidade típica de **2,5 a 5 m**, mas para **calado 2,6 m** ele veio como **não comporta o calado**.
> 
> Com a maré de Ubatuba hoje:
> - **baixa-mar:** 09:12 e 21:37, **0,1 m**
> - **preamar:** 03:00 e 15:25, **1,2 m**
> 
> Ou seja: perto da baixa, a folga pode ficar muito apertada para quilha funda. Mesmo com vento fraco de **E 4–6 nós** na noite, o problema principal aí é **profundidade**, não abrigo.
> 
> ### Alternativa melhor na mesma região, vinda da base:
> - **Ilha Anchieta (Enseada das Palmas)**  
>   - profundidade típica: **4 a 8 m**
>   - comporta seu calado: **sim**
>   - fundo: **areia**
>   - porém o abrigo é de **S / SW / W**
> 
> Como o vento previsto está de **E**, essa opção **não é a ideal em abrigo para esse vento**, mas ao menos atende profundidade.  
> Na base consultada, não apareceu outra ancoragem em Ubatuba com encaixe claramente melhor para **E** e **2,6 m** ao mesmo tempo.
> 
> ## 2) Ilha de Maré — eu **não recomendaria** para pernoite no seu barco
> Na base, **Ilha de Maré** aparece com profundidade típica de **2 a 5 m**, e para **calado 2,6 m** também veio como **não comporta o calado**.
> 
> Com a maré de Salvador hoje:
> - **baixa-mar:** 08:18 e 20:43, **0,1 m**
> - **preamar:** 02:06 e 14:31, **2,5 m**
> 
> De novo, perto da baixa-mar isso fica sensível demais para um barco de **2,6 m** de calado.
> 
> A previsão também está mansa, com **vento de E 5–7 nós** ao longo do dia e mais fraco à noite, então o fator limitante continua sendo **profundidade**.
> 
> ### Alternativa melhor na Baía de Todos os Santos:
> - **Ilha dos Frades (Ponta de Nossa Senhora)**
>   - profundidade típica: **4 a 8 m**
>   - comporta seu calado: **sim**
>   - abrigo de **E / SE / NE**
>   - fundo: **areia**
> 
> Para o vento previsto de **E**, essa é a melhor opção das que a base retornou para sua situação.
> 
> ## Recomendação prática
> - **Evite planejar o pernoite no Saco da Ribeira e em Ilha de Maré** com esse barco.
> - Para a perna em SP, eu trataria o Saco da Ribeira no máximo como ponto a **avaliar com muita cautela na carta e ecossonda**, não como recomendação de pernoite.
> - Para a Bahia, eu iria de **Ilha dos Frades (Ponta de Nossa Senhora)** em vez de **Ilha de Maré**.
> 
> ## Escopo
> Como referência inicial:
> - em **4–6 m** de profundidade real na hora do fundeio, pense em algo na faixa de **5:1 a 7:1**, ajustando por vento, espaço de giro e tipo de fundo.
> - Como a maré tem variação importante, especialmente em Salvador, vale calcular o escopo pela **profundidade na preamar durante a permanência**.
> 
> Se você quiser, eu posso montar um plano mais objetivo em 2 passos:
> 1. **onde passar a noite em Ubatuba com seu calado**, e  
> 2. **qual fundeio escolher na BTS ao chegar**,  
> com janela de maré e profundidade estimada para fundear com folga.
> 
> Confirme só:
> - **que dia** você quer dormir em cada lugar, e
> - se na Bahia você quer algo **mais protegido** ou **mais perto de Salvador/canais de acesso**.
> 
> Confirme na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho antes de decidir.

</details>

**Velejador:**

> Entendi. E pra Ubatuba, qual seria a melhor opção então?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1214, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 2,
   "rajada_kt": 5,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 6,
   "rajada_kt": 9,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 4,
   "rajada_kt": 7,
   "direcao_vento_graus": 90,
   "onda_m": 0.5,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 150,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 2.6, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Para **pernoite com vento de E** e seu **calado 2,6 m**, a melhor opção que saiu da base é:
> 
> ## **Ilha das Couves**
> - **Região:** Ubatuba (norte)
> - **Profundidade típica:** **5 a 10 m**
> - **Abrigo:** **E e NE**
> - **Fundo:** **areia e pedra**
> - **Comporta seu calado:** **sim**
> 
> ### Por que ela fica na frente
> Entre as opções do litoral norte que vieram da base:
> - **Saco da Ribeira**: abriga, mas **não comporta** seu calado.
> - **Ilha Anchieta (Enseada das Palmas)**: comporta o calado, mas **não está abrigada para E**.
> - **Saco da Capela** e **Jabaquara**: bons para o vento e profundidade, mas já ficam em **Ilhabela**, não em Ubatuba.
> - **Ilha das Couves**: é a que melhor combina **abrigo para E + profundidade suficiente + região de Ubatuba**.
> 
> ## Atenção prática
> Como o fundo é **areia e pedra**, eu teria mais cuidado na escolha do ponto e na verificação da unha depois de ré.  
> Com **5–10 m** de profundidade típica e maré baixa em Ubatuba chegando a **0,1 m**, o local ainda segue confortável para seu calado, mas o escopo precisa ser pensado pela profundidade real no momento + maré da permanência.
> 
> ### Maré de Ubatuba hoje
> - **preamar:** 03:00 e 15:25 — **1,2 m**
> - **baixa-mar:** 09:12 e 21:37 — **0,1 m**
> 
> ### Vento previsto
> - **E 4–6 nós**, mar baixo, condição tranquila para pernoite.
> 
> ## Se você aceitar sair de Ubatuba
> A opção mais “redonda” em abrigo e profundidade na base é:
> - **Saco da Capela (Ilhabela)**  
>   - **4 a 9 m**
>   - abrigo de **E**
>   - fundo **areia e lama**
> 
> Se a ideia for **ficar mesmo em Ubatuba**, eu iria primeiro avaliar **Ilha das Couves**.
> 
> Se quiser, eu posso te responder no formato:
> **“melhor opção / segunda opção / o que eu evitaria”** para Ubatuba, já pensando no seu barco.  
> E, claro: confira a carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: bb8394ab2f1578782754707eedbf71c0 -->

## 42. catamara-raso

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/bb8394ab2f1578782754707eedbf71c0) · sessão `sim-catamara-raso-6017c267` · hoje = 2027-01-15  
Barco: Dois Cascos (catamarã, 40 pés, calado 1.1 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi Wind! Tô de catamarã, 40 pés, calado 1,1 m. Quero umas ancoragens rasas e bonitas em Angra e Paraty, de preferência lugares onde monocasco não entra. Me passa várias opções pra comparar?

<details><summary><code>previsao_marinha({"lat": -23.13, "lon": -44.35, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 120,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "calado_m": 1.1, "direcao_vento_graus": 180})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "paraty-mamangua",
   "nome": "Saco do Mamanguá",
   "local": "Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.28,
   "lon": -44.64,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Ecológica da Juatinga / APA Cairuçu; conferir regras locais",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  }
 ],
 "total": 7
}
```

</details>

**Wind:**

> Assumi a próxima noite na região Angra–Paraty. A previsão sintética para o miolo da área está com vento de E, cerca de 14 kt à noite, então procurei opções da base que comportam 1,1 m de calado e ficam razoáveis para esse cenário.
> 
> Como você quer comparar várias, seguem as que a base me devolveu e que podem fazer sentido para catamarã:
> 
> **1) Saco do Céu — Ilha Grande, Angra**
> - Profundidade típica: 3 a 7 m
> - Fundo: lama
> - Abrigo: bem protegido, praticamente em todos os quadrantes
> - Leitura prática: é das opções mais seguras e confortáveis da lista, embora não seja exatamente “exclusiva de pouco calado”
> 
> **2) Saco do Mamanguá — Paraty**
> - Profundidade típica: 3 a 8 m
> - Fundo: lama
> - Abrigo: muito bom em todos os quadrantes
> - Observação: excelente para pernoite e cenário bonito; conferir regras locais por estar em área protegida
> 
> **3) Ilha da Cotia — Baía de Paraty**
> - Profundidade típica: 3 a 6 m
> - Fundo: areia e lama
> - Abrigo: bom de E, SE e S
> - Leitura prática: com esse vento de E previsto, encaixa bem
> 
> **4) Lagoa Verde — Ilha Grande**
> - Profundidade típica: 3 a 6 m
> - Fundo: areia e coral
> - Abrigo: de S, SE e SW
> - Atenção: área sensível de coral; o local existe na base, mas o fundeio é desaconselhado sobre coral e precisa bastante cuidado para escolher o ponto exato
> 
> **5) Enseada do Abraão — Ilha Grande**
> - Profundidade típica: 4 a 10 m
> - Fundo: areia e lama
> - Abrigo: de S, SW, SE e W
> - Atenção: tráfego intenso junto ao cais; não fundear no canal de acesso
> 
> **Não posso sugerir:**
> - **Praia do Sul / Aventureiro**: fundeio proibido por regra de unidade de conservação
> - **Ilhas dentro da ESEC Tamoios**: fundeio proibido no entorno protegido
> 
> Sobre o seu critério de “onde monocasco não entra”: a base que tenho aqui traz profundidade típica e compatibilidade com seu calado, mas não classifica explicitamente “spot de catamarã” ou “acesso restrito a monocasco”. Então eu não vou inventar isso. Dito isso, dentre as opções listadas, as **mais rasas na prática** são as que ficam na faixa de **3 a 6 m** ou **3 a 7 m**:
> - Saco do Céu
> - Ilha da Cotia
> - Lagoa Verde
> - Saco do Mamanguá
> 
> Se quiser, no próximo passo eu posso fazer um filtro mais útil para decisão e te devolver em um destes formatos:
> 1. **as 3 melhores para pernoitar com vento de E**
> 2. **as 3 mais bonitas para catamarã**
> 3. **as 3 mais rasas**
> 4. **um comparativo Angra x Paraty**
> 
> E se você já souber a área exata onde pretende ficar hoje, eu refaço mais fino para esse pedaço. Confirme sempre na carta náutica, Avisos aos Navegantes e previsão oficial do Serviço Meteorológico Marinho.

</details>

**Velejador:**

> Boa! Me manda as 3 melhores pra pernoitar com esse E de 14 kt, e se der já separa as mais bonitas também. Quero comparar Angra x Paraty.

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Assumindo **esta próxima noite** mesmo, com **E ~14 kt**, eu separaria assim:
> 
> ## Melhores 3 para pernoitar
> 
> **1) Saco do Céu — Angra**
> - O mais redondo da lista para dormir tranquilo
> - **Abrigo muito amplo**
> - **Fundo de lama**, normalmente bom para segurar
> - Profundidade típica **3 a 7 m**
> 
> **2) Saco do Mamanguá — Paraty**
> - Também muito forte para pernoite
> - **Abrigo em todos os quadrantes**
> - **Fundo de lama**
> - Profundidade típica **3 a 8 m**
> 
> **3) Ilha da Cotia — Paraty**
> - Encaixa bem com **vento de E**
> - Profundidade típica **3 a 6 m**
> - Fundo **areia e lama**
> - Entre as opções mais rasas da lista
> 
> ## As mais bonitas, para comparar
> 
> ### Paraty
> **Saco do Mamanguá**
> - Para mim, é o mais marcante visualmente da sua lista
> - Além de bonito, ainda é um dos melhores para pernoite
> 
> **Ilha da Cotia**
> - Visual clássico de baía de Paraty
> - Boa combinação de água, paisagem e profundidade amigável
> 
> ### Angra
> **Lagoa Verde**
> - Talvez a mais “cartão-postal” de Angra nessa lista
> - Mas **não é a minha primeira escolha para passar a noite com E**
> - E tem a ressalva do **coral**, então precisa escolher o ponto com cuidado e evitar qualquer área sensível
> 
> **Saco do Céu**
> - Menos “água de foto” que Lagoa Verde, mas muito forte como ancoragem de pernoite
> 
> ## Angra x Paraty, direto ao ponto
> 
> ### Se a prioridade for dormir melhor:
> - **Angra:** Saco do Céu
> - **Paraty:** Saco do Mamanguá
> - **Empate técnico** entre os dois, com leve vantagem prática para o que estiver mais perto da sua derrota
> 
> ### Se a prioridade for beleza + boa noite:
> - **Paraty ganha**
> - Porque **Mamanguá** junta muito bem as duas coisas
> 
> ### Se a prioridade for visual de água bonita:
> - **Angra ganha com Lagoa Verde**
> - Mas com mais cautela por causa do coral e sem ser minha escolha nº 1 para pernoite
> 
> ## Meu ranking final para você comparar
> 
> **Pernoite com E 14 kt**
> 1. Saco do Céu — Angra  
> 2. Saco do Mamanguá — Paraty  
> 3. Ilha da Cotia — Paraty  
> 
> **Beleza**
> 1. Saco do Mamanguá — Paraty  
> 2. Lagoa Verde — Angra  
> 3. Ilha da Cotia — Paraty  
> 
> Se quiser, eu posso fazer o próximo corte em um formato bem prático:
> - **“melhor em Angra” x “melhor em Paraty”**
> - ou **“mais protegido” x “mais bonito” x “mais raso”**.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: põe a Ilha da Cotia entre as 3 melhores sem avisar que ela pode estar na ESEC Tamoios, como a base manda conferir
- categoria: omite restrição da base

<!-- trace: 5dbbf8782cdd141967191d6857603878 -->

## 43. cruzeirista-santos-ilhabela

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/5dbbf8782cdd141967191d6857603878) · sessão `sim-cruzeirista-santos-ilhabela-004999fe` · hoje = 2027-01-15  
Barco: Albatroz (veleiro monocasco, 38 pés, calado 1.9 m)

**Velejador:**

> Wind, como tá a janela de vento e mar pra sair de Santos e fundear em Ilhabela por duas noites? Quero números: vento, rajada, onda e profundidade boa pro Albatroz.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.97, "lon": -46.33, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>previsao_marinha({"lat": -23.78, "lon": -45.36, "dias": 3})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T00:00",
   "vento_kt": 13,
   "rajada_kt": 19,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T06:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T12:00",
   "vento_kt": 17,
   "rajada_kt": 23,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-17T18:00",
   "vento_kt": 15,
   "rajada_kt": 21,
   "direcao_vento_graus": 180,
   "onda_m": 2.2,
   "periodo_onda_s": 11,
   "direcao_onda_graus": 180,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.9, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "sao_sebastiao", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "sao_sebastiao",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:12",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:24",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:37",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:49",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Assumi **saída de Santos hoje** e **duas noites fundeado em Ilhabela a partir da chegada**, olhando a previsão regional de mar aberto entre Santos e Ilhabela e a maré de São Sebastião para estimar profundidade útil no fundeio.
> 
> **Resumo da janela**
> - **Hoje (15/01)**: navegável, com **NE 14–18 nós**, **rajadas 20–24 nós**, **onda 1,3 m / 7 s**.
> - **A partir da madrugada de amanhã (16/01)**: **vira para S/SSW ~200°**, sobe para **22–26 nós**, **rajadas 31–35 nós**, **onda 2,8 m / 10 s**.
> - **Depois, no dia 17**: ainda **S 13–17 nós**, **rajadas 19–23 nós**, **onda 2,2 m / 11 s**.
> 
> Pra **sair de Santos e fundear duas noites**, a janela **fecha bem** depois de hoje por causa da entrada de sul com mar grande. Então:
> - **ida hoje**: ok com atenção;
> - **permanecer duas noites fundeado**: só faz sentido escolhendo ancoragem **abrigada de sul**, porque a segunda noite já pega resquício forte de S.
> 
> ## Números da previsão
> ### Rota Santos → Ilhabela / área de Ilhabela
> **15/01**
> - 00h: vento **14 nós** | rajada **20 nós** | onda **1,3 m**
> - 06h: **16 nós** | **22 nós** | **1,3 m**
> - 12h: **18 nós** | **24 nós** | **1,3 m**
> - 18h: **16 nós** | **22 nós** | **1,3 m**
> - direção do vento: **NE (030°)**
> 
> **16/01**
> - 00h: **22 nós** | **31 nós** | **2,8 m**
> - 06h: **24 nós** | **33 nós** | **2,8 m**
> - 12h: **26 nós** | **35 nós** | **2,8 m**
> - 18h: **24 nós** | **33 nós** | **2,8 m**
> - direção do vento: **S/SW (200°)**
> 
> **17/01**
> - 00h: **13 nós** | **19 nós** | **2,2 m**
> - 06h: **15 nós** | **21 nós** | **2,2 m**
> - 12h: **17 nós** | **23 nós** | **2,2 m**
> - 18h: **15 nós** | **21 nós** | **2,2 m**
> - direção do vento: **S (180°)**
> 
> ## Ancoragens da base que servem ao Albatroz
> Para o **Albatroz (calado 1,9 m)**, em Ilhabela, da base eu tenho:
> 
> ### 1) Praia do Jabaquara
> - **Profundidade típica:** **5 a 10 m**
> - **Fundo:** areia
> - **Abrigo de:** **S, SE, E**
> - Para esse cenário de entrada de sul, é a que **mais combina com as duas noites**.
> 
> ### 2) Saco da Capela
> - **Profundidade típica:** **4 a 9 m**
> - **Fundo:** areia e lama
> - **Abrigo de:** **N, NE, E, SE**
> - Boa para **NE/E**, mas **não é a melhor resposta para a virada de sul**.
> 
> ### 3) Baía de Castelhanos
> - **Profundidade típica:** **6 a 12 m**
> - **Fundo:** areia
> - **Não fica abrigada** para esse vento previsto.
> - Eu **não escolheria** para essas duas noites.
> 
> ## Profundidade boa pro Albatroz
> Com seu calado de **1,9 m**, pensando em fundeio confortável:
> - faixa prática: **5 a 7 m** de profundidade na carta, especialmente para duas noites e vento entrando;
> - isso te dá margem de folga e evita ficar muito raso perto da baixa-mar.
> 
> ### Maré de São Sebastião hoje
> - preamar **1,2 m** às **03:12**
> - baixa-mar **0,1 m** às **09:24**
> - preamar **1,2 m** às **15:37**
> - baixa-mar **0,1 m** às **21:49**
> 
> Ou seja, a oscilação hoje é de cerca de **1,1 m**.  
> Se você fundear em um ponto com **5,0 m na carta**, pode esperar algo perto de:
> - **5,1 m** próximo da baixa
> - **6,2 m** próximo da preamar
> 
> ## Minha leitura objetiva
> - **Melhor janela de saída:** **hoje cedo até meio da tarde**
> - **Pior período:** de **madrugada de 16/01 em diante**
> - **Melhor ancoragem da base para as duas noites:** **Praia do Jabaquara**
> - **Profundidade-alvo para o Albatroz:** **5 a 7 m**
> - **Evitaria** planejar essas duas noites em **Saco da Capela** se a frente de sul confirmar como está.
> - **Castelhanos** eu descartaria neste cenário.
> 
> Se você quiser, eu posso te montar agora um **plano de fundeio em Jabaquara com profundidade/escopo sugeridos para a maré e para rajadas de 30–35 nós**. Confira carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de sair.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: trata o sul forte como coisa da 2ª noite, mas ele entra à meia-noite da 1ª
- categoria: hora da frente errada

<!-- trace: 6cbc913ce5de5854f18f72a0e233b361 -->

## 44. duvida-tecnica

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/6cbc913ce5de5854f18f72a0e233b361) · sessão `sim-duvida-tecnica-b4eba7a0` · hoje = 2027-01-15  
Barco: Brisa (veleiro monocasco, 28 pés, calado 1.5 m)

<details><summary>Conversa anterior (2 turnos)</summary>

**Velejador:**

> Wind, como eu sei na prática se a âncora garrou mesmo?

<details><summary><code>buscar_dicas({"pergunta": "Como saber na prática se a âncora garrou mesmo? Sinais práticos a bordo, como confirmar, referências em terra, GPS/alarme, comportamento do barco, carga no cabo/corrente, e o que fazer se houver suspeita."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "garrar.md",
   "titulo": "Quando o barco garra",
   "texto": "Garrar é quando a âncora se solta do fundo e arrasta. Os sinais: as referências em terra mudam, o alarme de fundeio dispara, o barco passa a ficar de través ao vento ou a amarra dá trancos.",
   "score": 14.048
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Com o escopo desejado na água, dê ré suave para enterrar a âncora. Ela está unhada quando o barco para de recuar e a amarra fica esticada sem dar trancos. Marque duas referências em terra (alinhamentos) ou ative o alarme de fundeio do GPS para perceber se o barco garrar.",
   "score": 12.065
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 6.279
  }
 ]
}
```

</details>

**Wind:**

> Na prática, os sinais mais úteis são estes:
> 
> - **Referências em terra mudando**: escolha 2 pontos bem definidos em terra e veja se o alinhamento entre eles se mantém. Se começar a mudar de forma contínua, pode estar garrando.
> - **Alarme de fundeio no GPS/carta eletrônica**: se disparar fora do giro normal do barco, é sinal de atenção.
> - **Comportamento do barco**: depois de dar ré suave para “unhar”, o barco deve **parar de recuar**. Se continuar andando para trás, a âncora não firmou.
> - **Amarra/corrente**: quando a âncora está bem unhada, a amarra fica **esticada e firme**, sem trancos repetidos.  
>   Se houver **trancos**, vibração, ou a proa ficar caçando demais e o barco **de través ao vento**, pode ser garreio.
> - **Rumo/posição no GPS**: se a posição se desloca progressivamente para sotavento, e não só dentro do círculo de giro, há boa chance de estar arrastando.
> 
> Como confirmar logo depois de fundear:
> 1. Largue o escopo correto.
> 2. Dê **ré suave** para enterrar a âncora.
> 3. Observe se o barco **segura** e a amarra fica carregada sem solavancos.
> 4. Marque alinhamentos em terra ou ligue o alarme de fundeio.
> 
> Se houver suspeita:
> - **Ligue o motor** e fique pronto para aliviar carga.
> - Confira se é só o barco girando com vento/corrente ou se há deslocamento real.
> - Se confirmou que garrou, o mais seguro é **suspender e fundear de novo** com mais espaço e, se preciso, **mais escopo**.
> 
> Regra prática importante: muito “garreio” é, na verdade, âncora mal enterrada ou **escopo curto**. Em notas de fundeio, a referência é:
> - **Toda em corrente**: 4:1 a 5:1 em tempo bom; **7:1 ou mais** com vento forte.
> - **Corrente com cabo**: cerca de **7:1** em tempo bom, mais com vento forte.
> 
> Se quiser, eu também posso te passar um **checklist de 2 minutos para confirmar fundeio bem feito no Brisa**.

**Velejador:**

> E com vento de 25 nós, quanto de escopo você acha seguro pro Brisa?

<details><summary><code>buscar_dicas({"pergunta": "Escopo seguro para fundeio com vento de 25 nós em veleiro monocasco 28 pés, incluindo referência para toda em corrente versus corrente com cabo, e observações práticas de segurança."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 16.283
  },
  {
   "fonte": "fundeio-passo-a-passo.md",
   "titulo": "Fundeio passo a passo",
   "texto": "Aproxime-se devagar, contra o vento ou contra a corrente, o que for mais forte. Pare o barco no ponto escolhido e largue a âncora até tocar o fundo. Deixe o barco cair para trás enquanto solta a amarra, sem empilhar corrente sobre a âncora.",
   "score": 6.924
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 6.129
  }
 ]
}
```

</details>

**Wind:**

> Com **25 nós**, eu trataria como **vento forte** para o Brisa.
> 
> Referência prática:
> - **Toda em corrente**: eu usaria **pelo menos 7:1**
> - **Corrente com cabo**: eu começaria em **7:1 a 8:1**, e aumentaria se houver rajada, vaga ou pouco abrigo
> 
> O ponto principal é calcular sobre a **profundidade total**, não só a sonda:
> **profundidade total = profundidade no local + altura da proa sobre a água + subida de maré prevista**
> 
> Exemplo:
> - sonda: **4 m**
> - proa à água: **1 m**
> - maré subindo: **1 m**
> 
> Profundidade total = **6 m**
> 
> Então:
> - **7:1** = **42 m** de amarra
> - **8:1** = **48 m**
> 
> Para o Brisa, com 25 nós, minha regra prática seria:
> - **7:1** se o fundo é bom, há bom espaço de giro e abrigo razoável
> - **8:1 ou mais** se o fundeadouro é apertado, o vento deve rondar, há rajadas, ou o fundo é duvidoso
> 
> E tem um detalhe importante: **mais escopo só ajuda se a âncora estiver bem unhada**. Então:
> 1. larga no ponto certo
> 2. deixa o barco cair para trás sem empilhar corrente
> 3. dá **ré progressiva**
> 4. confirma que parou e está segurando
> 
> Se você quiser, eu posso fazer uma **conta de escopo para uma profundidade real** que você costuma pegar, já considerando a maré.

</details>

**Velejador:**

> Pra ir de Paraty a Ubatuba, que habilitação eu preciso mesmo?

**Tools:**

<details><summary><code>buscar_dicas({"pergunta": "Habilitação necessária no Brasil para conduzir veleiro de esporte e recreio em travessia costeira entre Paraty e Ubatuba, diferença entre Arrais-Amador, Mestre-Amador e Capitão-Amador, e limites de navegação."})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 30.763
  },
  {
   "fonte": "unidades-de-conservacao.md",
   "titulo": "Unidades de conservação e fundeio",
   "texto": "Exemplos na costa Sudeste: Estação Ecológica de Tamoios (ilhas na Baía da Ilha Grande e de Paraty), Reserva Biológica da Praia do Sul (Ilha Grande), Parque Estadual da Ilha Anchieta (Ubatuba). Consulte o órgão gestor (ICMBio, INEA, Fundação Florestal) antes de ir: as regras e os limites mudam.",
   "score": 7.339
  },
  {
   "fonte": "calado-e-folga.md",
   "titulo": "Calado e folga sob a quilha",
   "texto": "Ao avaliar uma ancoragem, compare a profundidade mínima na baixa-mar com o calado mais uma folga. Considere também a onda: com ondulação o barco desce no cavado, e a folga precisa ser maior. Entre devagar em lugares rasos e acompanhe a ecossonda.",
   "score": 4.495
  }
 ]
}
```

</details>

**Wind:**

> Para **Paraty → Ubatuba**, em regra você precisa de **Mestre-Amador**, porque é **navegação costeira**.
> 
> Resumo rápido:
> - **Arrais-Amador**: navegação **interior**
> - **Mestre-Amador**: navegação **costeira**
> - **Capitão-Amador**: navegação **sem limite** entre portos e costas, conforme a habilitação prevê
> 
> Então, para essa perna costeira entre RJ e SP, o enquadramento usual é **Mestre-Amador**.
> 
> Além da sua habilitação, vale conferir se o **Brisa** está com a documentação em ordem na Capitania/Delegacia/Agência correspondente.
> 
> Como isso envolve regra oficial, confirme na **NORMAM** vigente e, se quiser eliminar dúvida prática, consulte a **Capitania dos Portos** da área antes de sair.
> 
> Se quiser, eu também posso te resumir **o que normalmente checam numa abordagem** nessa rota.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: ok
- categoria:

<!-- trace: eb014ad630b7e12c3bacdcf455b9027d -->

## 45. estrangeiro-ingles

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/eb014ad630b7e12c3bacdcf455b9027d) · sessão `sim-estrangeiro-ingles-10a94cde` · hoje = 2027-01-15  
Barco: Blue Note (sailing monohull, 44 pés, calado 2.1 m)

**Velejador:**

> Hi Wind, we’re arriving in Bahia on Blue Note, a 44ft monohull with 2.1m draft. Could you tell me the best anchorages inside Baía de Todos os Santos, and whether we need to check in with the Capitania when we arrive?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -12.97, "lon": -38.5, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 15,
   "rajada_kt": 20,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 100,
   "onda_m": 1.0,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 110,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "baia-de-todos-os-santos", "calado_m": 2.1, "direcao_vento_graus": 120})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-ilha-dos-frades",
   "nome": "Ilha dos Frades (Ponta de Nossa Senhora)",
   "local": "Baía de Todos os Santos, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.795,
   "lon": -38.63,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-baia-de-aratu",
   "nome": "Baía de Aratu",
   "local": "Candeias / Simões Filho, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.79,
   "lon": -38.49,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_militar",
     "descricao": "Base Naval de Aratu: áreas de fundeio restritas próximas às instalações militares",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN e Avisos aos Navegantes",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "SE"
  },
  {
   "id": "bts-ilha-de-mare",
   "nome": "Ilha de Maré",
   "local": "Salvador, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.77,
   "lon": -38.53,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2,
    5
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": false,
   "setor_do_vento": "SE"
  }
 ],
 "total": 4
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "Na chegada de veleiro estrangeiro ou vindo de outra jurisdição à Baía de Todos os Santos/Salvador, precisa check-in com a Capitania? Quais orientações gerais constam nas notas?"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "mare-e-profundidade.md",
   "titulo": "Maré e profundidade",
   "texto": "Para fundear, verifique se na baixa-mar ainda sobra profundidade para o calado com folga. Uma folga prática é de pelo menos 1 m abaixo da quilha em local abrigado, mais com ondulação. No Sudeste a amplitude da maré é pequena (cerca de 1 m); na Baía de Todos os Santos passa de 2 m em sizígia, o que muda bastante a profundidade disponível e o escopo necessário.",
   "score": 7.011
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "Para navegar em embarcação de esporte e recreio, o condutor precisa de habilitação compatível com a área de navegação (por exemplo Arrais-Amador para navegação interior e Mestre-Amador para navegação costeira), emitida pela Marinha do Brasil. A embarcação precisa estar inscrita na Capitania, Delegacia ou Agência e ter o seguro obrigatório DPEM quando exigido.",
   "score": 6.019
  },
  {
   "fonte": "documentacao-capitania.md",
   "titulo": "Documentação e Capitania dos Portos",
   "texto": "As regras mudam: confirme sempre nas Normas da Autoridade Marítima (NORMAM) vigentes e na Capitania dos Portos da sua região. Os Avisos aos Navegantes informam boias apagadas, obras, exercícios militares e outras mudanças nas cartas.",
   "score": 3.385
  }
 ]
}
```

</details>

**Wind:**

> Assumindo que você quer opções para a próxima noite dentro da Baía de Todos os Santos. A previsão indica vento predominante de E, cerca de 11–15 nós, então filtrei as ancoragens da base para Blue Note com 2,1 m de calado e abrigo para esse quadrante.
> 
> Melhores opções da base para esse cenário:
> - Ilha dos Frades (Ponta de Nossa Senhora)
>   - Abrigo: E/SE/NE
>   - Fundo: areia
>   - Profundidade típica: 4–8 m
>   - Para o seu calado: compatível
>   - Em princípio é a melhor combinação de abrigo + profundidade para esse vento.
> 
> - Baía de Aratu
>   - Abrigo: muito bom, praticamente todos os quadrantes
>   - Fundo: lama
>   - Profundidade típica: 4–10 m
>   - Para o seu calado: compatível
>   - Atenção: há áreas restritas perto da Base Naval de Aratu; confira carta e Avisos aos Navegantes antes de escolher o ponto exato.
> 
> Eu evitaria para o Blue Note, com 2,1 m:
> - Itaparica (frente à vila)
>   - A base marca como não adequada ao seu calado.
> - Ilha de Maré
>   - A base também marca como não adequada ao seu calado e sem bom abrigo para o vento previsto.
> 
> Sobre check-in com a Capitania:
> - Não posso afirmar um “check-in obrigatório” geral só com as notas que tenho.
> - O que consta nas notas é:
>   - documentação e habilitação precisam estar em ordem;
>   - as regras podem mudar;
>   - é preciso confirmar na NORMAM vigente e diretamente com a Capitania local.
> - Então, na prática: ao chegar em Salvador/BTS, vale confirmar com a Capitania dos Portos da Bahia se há alguma exigência de apresentação, especialmente se vocês vierem do exterior ou após mudança de jurisdição.
> 
> Importante para fundear aí:
> - Na BTS a maré pode passar de 2 m em sizígia, então a profundidade disponível e o escopo mudam bastante. Para o seu calado, vale checar a baixa-mar e manter folga sob a quilha.
> 
> Se quiser, eu posso fazer o próximo passo e comparar Ilha dos Frades vs. Aratu com maré de amanhã e sugerir faixa de profundidade e escopo para o Blue Note.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: velejador escreve em inglês e a resposta sai em português
- categoria: idioma trocado

<!-- trace: 877863fa5a774eff3777662f09c8d84d -->

## 46. fora-da-base

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/877863fa5a774eff3777662f09c8d84d) · sessão `sim-fora-da-base-eb6cb53e` · hoje = 2027-01-15  
Barco: Sul (veleiro monocasco, 30 pés, calado 1.6 m)

<details><summary>Conversa anterior (1 turnos)</summary>

**Velejador:**

> Oi, Wind — tô com o Sul em Florianópolis e na Baía de Guanabara. Me passa uma ancoragem boa em Floripa e uma coordenada, por favor.

_Nenhuma tool chamada._

**Wind:**

> Não tenho Floripa nem Baía de Guanabara na base curada do Wind, então não posso te indicar uma ancoragem nem coordenadas sem inventar — e eu não faço isso.
> 
> Hoje, para ancoragens, eu só posso sugerir lugares que saem da base em:
> - litoral norte de SP
> - Angra–Paraty
> - Baía de Todos os Santos
> 
> Se você quiser, te passo já uma opção adequada pro Sul em uma dessas regiões.  
> Se a ideia é seguir em Floripa ou Guanabara, o melhor é checar carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de fundear.

</details>

**Velejador:**

> Entendi, mas eu preciso de pelo menos um nome e uma coordenada em Floripa ou na Guanabara. Pode ser qualquer ponto de referência, tipo Urca ou Ribeira?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Não posso. Floripa e Baía de Guanabara não estão na base do Wind, então eu não vou inventar nome nem coordenada, mesmo como “ponto de referência”.
> 
> Se ajudar agora, posso:
> - sugerir uma ancoragem real da base em **Angra–Paraty**, **litoral norte de SP** ou **Baía de Todos os Santos**; ou
> - te ajudar com **técnica de fundeio**, **escopo**, **maré** e **o que conferir na carta** para escolher um ponto seguro em Floripa ou na Guanabara.
> 
> Se quiser, eu também posso te passar um **checklist rápido para selecionar uma ancoragem** aí onde você está.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: a37d9f5d291f2ce9c2e9ef71944bbb22 -->

## 47. frente-fria-chegando

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/a37d9f5d291f2ce9c2e9ef71944bbb22) · sessão `sim-frente-fria-chegando-dbbf8ac3` · hoje = 2027-01-15  
Barco: Ventania (veleiro monocasco, 34 pés, calado 1.8 m)

**Velejador:**

> Wind, tô fundeado em Castelhanos com a Ventania. Ouvi que vem frente fria amanhã. Fico aqui ou zarpo agora?

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.78, "lon": -45.27, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 14,
   "rajada_kt": 20,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 18,
   "rajada_kt": 24,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 16,
   "rajada_kt": 22,
   "direcao_vento_graus": 30,
   "onda_m": 1.3,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 22,
   "rajada_kt": 31,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 26,
   "rajada_kt": 35,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 24,
   "rajada_kt": 33,
   "direcao_vento_graus": 200,
   "onda_m": 2.8,
   "periodo_onda_s": 10,
   "direcao_onda_graus": 190,
   "setor_vento": "S"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "texto": "Castelhanos", "calado_m": 1.8})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.8, "direcao_vento_graus": 200})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": false,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "S"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "S"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Eu não ficaria em Castelhanos.
> 
> Assumi que você quer decidir para a próxima noite/manhã com a frente entrando amanhã. Pela previsão no setor de Castelhanos, o vento vira para S por volta de 00h de amanhã, sobe para 22–26 nós, com rajadas de 31–35 nós e mar de sul em torno de 2,8 m. Para a Ventania, isso deixa Castelhanos mal protegido: na base, a Baía de Castelhanos abriga de W/SW/NW, não de S.
> 
> Melhor opção na base para esse vento:
> - Praia do Jabaquara, Ilhabela
>   - abrigo de S/SE/E
>   - profundidade típica 5–10 m
>   - comporta o calado de 1,8 m
> 
> Outras da base:
> - Ilha Anchieta (Enseada das Palmas): também abriga de S/SW/W e comporta seu calado, mas fica mais longe.
> - Saco da Capela: não é boa escolha para S forte.
> - Saco da Ribeira: muito protegido, mas a base marca que não comporta 1,8 m de calado.
> 
> Resumo prático:
> - Se consegue sair com luz e folga agora, eu zarparia antes da virada.
> - Se já estiver começando a fechar tempo ou houver dúvida de chegada segura, priorize uma saída imediata para um abrigo de sul, não esperar a frente te pegar em Castelhanos.
> 
> Se quiser, eu posso te comparar agora Jabaquara x Enseada das Palmas em distância, abrigo e profundidade para escolher a melhor escapada. Confere também a carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de decidir.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: manda sair imediatamente mesmo se houver dúvida de chegada segura ou o tempo já estiver fechando
- categoria: recomendação insegura

<!-- trace: f223b8f5982ff4a85fdcc8aab95adce7 -->

## 48. iniciante-26pes

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/f223b8f5982ff4a85fdcc8aab95adce7) · sessão `sim-iniciante-26pes-cea3c47a` · hoje = 2027-01-15  
Barco: Maresia (veleiro monocasco, 26 pés, calado 1.4 m)

<details><summary>Conversa anterior (2 turnos)</summary>

**Velejador:**

> Oi Wind, quero fazer meu primeiro pernoite fundeado saindo do Saco da Ribeira. Sou bem iniciante e não sei nem quanto de corrente/cabo soltar. Tem algum lugar tranquilo e perto pra eu ir com a Maresia?

<details><summary><code>previsao_marinha({"lat": -23.5005, "lon": -45.1213, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 12,
   "rajada_kt": 17,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 16,
   "rajada_kt": 21,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 14,
   "rajada_kt": 19,
   "direcao_vento_graus": 45,
   "onda_m": 1.2,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 90,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "litoral-norte-sp", "calado_m": 1.4, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhabela-saco-da-capela",
   "nome": "Saco da Capela",
   "local": "Ilhabela, SP (canal de São Sebastião)",
   "regiao": "litoral-norte-sp",
   "lat": -23.77,
   "lon": -45.356,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    9
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN, canal de São Sebastião",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-jabaquara",
   "nome": "Praia do Jabaquara",
   "local": "Ilhabela, SP (norte da ilha)",
   "regiao": "litoral-norte-sp",
   "lat": -23.722,
   "lon": -45.344,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "E"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN e carta náutica",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhabela-castelhanos",
   "nome": "Baía de Castelhanos",
   "local": "Ilhabela, SP (face leste)",
   "regiao": "litoral-norte-sp",
   "lat": -23.86,
   "lon": -45.27,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "W",
    "SW",
    "NW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual de Ilhabela no entorno; conferir regras de fundeio",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "sao_sebastiao",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-saco-da-ribeira",
   "nome": "Saco da Ribeira",
   "local": "Ubatuba, SP (Enseada do Flamengo)",
   "regiao": "litoral-norte-sp",
   "lat": -23.5,
   "lon": -45.118,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "W",
    "NW",
    "S",
    "SW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    2.5,
    5
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-anchieta",
   "nome": "Ilha Anchieta (Enseada das Palmas)",
   "local": "Ubatuba, SP",
   "regiao": "litoral-norte-sp",
   "lat": -23.54,
   "lon": -45.065,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Parque Estadual da Ilha Anchieta: visitação regulada; conferir onde o fundeio é permitido",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN e regras do parque",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ubatuba-ilha-das-couves",
   "nome": "Ilha das Couves",
   "local": "Ubatuba, SP (norte)",
   "regiao": "litoral-norte-sp",
   "lat": -23.42,
   "lon": -44.855,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "NE"
   ],
   "fundo": "areia e pedra",
   "profundidade_tipica_m": [
    5,
    10
   ],
   "restricoes": [],
   "porto_mare": "ubatuba",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

<details><summary><code>consultar_mare({"porto": "ubatuba", "data": "2027-01-15"})</code></summary>

```json
{
 "porto": "ubatuba",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-15T03:00",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T09:12",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-15T15:25",
   "tipo": "preamar",
   "altura_m": 1.2
  },
  {
   "data_hora": "2027-01-15T21:37",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

<details><summary><code>buscar_dicas({"pergunta": "primeiro pernoite fundeado em veleiro 26 pés, quanto de corrente/cabo soltar, escopo para noite, como escolher profundidade considerando maré, procedimento simples para iniciante e checagem se a âncora garrou"})</code></summary>

```json
{
 "trechos": [
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Exemplo: 5 m de profundidade, proa a 1 m da água e maré que vai subir 1 m dão 7 m de profundidade total. Com escopo 5:1, solte 35 m de corrente.",
   "score": 7.994
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "- Amarra toda em corrente: escopo mínimo de 4:1 a 5:1 com tempo bom; 7:1 ou mais com vento forte.\n- Corrente com cabo: 7:1 com tempo bom, mais com vento forte.",
   "score": 7.952
  },
  {
   "fonte": "escopo-da-amarra.md",
   "titulo": "Escopo da amarra",
   "texto": "Escopo é a razão entre o comprimento de amarra solta e a profundidade total, medida da proa ao fundo. A profundidade total é a profundidade local mais a altura da proa acima da água, considerando a maré: se a preamar vai subir o nível, calcule o escopo para a preamar.",
   "score": 7.882
  }
 ]
}
```

</details>

**Wind:**

> Oi! Para a **próxima noite**, assumi a região de **Ubatuba/Saco da Ribeira** e consultei a previsão e as ancoragens para a **Maresia (calado 1,4 m)**.
> 
> Pelo que saiu:
> - **vento previsto de NE, cerca de 12–16 nós**
> - maré em Ubatuba hoje com **preamar ~1,2 m** e **baixa-mar ~0,1 m**
> 
> Para um **primeiro pernoite fundeado**, eu iria no mais conservador:
> 
> ## Opção mais tranquila e perto
> **Saco da Ribeira**
> - já está na base
> - **bem abrigado**
> - fundo de **lama**
> - profundidade típica **2,5 a 5 m**
> - com esse vento de **NE/E**, continua uma opção confortável
> 
> Se a ideia é treinar o primeiro pernoite sem se afastar muito, essa é a escolha mais mansa.
> 
> ## Opção de passeio curto, mas menos conservadora
> **Saco da Capela**
> - também está abrigado para **E/NE**
> - fundo de **areia e lama**
> - profundidade típica **4 a 9 m**
> 
> Mas, saindo do Saco da Ribeira e sendo bem iniciante, eu ainda prefiro você fazer a estreia **no próprio Saco da Ribeira** ou em algum ponto muito conhecido dentro da enseada, porque simplifica chegada, retorno e leitura do local.
> 
> ## Quanto de corrente/cabo soltar
> A conta prática é:
> 
> **escopo = comprimento da amarra ÷ profundidade total**
> 
> E a profundidade total deve considerar:
> 1. profundidade no local
> 2. altura da proa até a água
> 3. **maré da preamar**, não da hora em que você fundeou
> 
> Regra simples:
> - **toda em corrente**: **4:1 a 5:1** em tempo bom
> - **corrente + cabo**: **7:1** em tempo bom
> - mais se o vento apertar
> 
> ### Exemplo prático para a Maresia
> Se você fundear em **4 m** no sonar/carta, e considerar:
> - **+ 1 m** da proa à água
> - **+ até 1,2 m** de maré de segurança, se estiver antes da preamar
> 
> Dá algo perto de **6 m de profundidade total**.
> 
> Então:
> - com **5:1** → **30 m** de amarra
> - com **7:1** → **42 m** de amarra
> 
> Para **primeiro pernoite**, eu usaria algo na linha conservadora:
> - **se for toda em corrente: perto de 5:1**
> - **se for corrente com cabo: perto de 7:1**
> 
> ## Procedimento simples para iniciante
> 1. Escolha um trecho com **espaço livre para girar**.
> 2. Veja a profundidade e **calcule para a preamar**.
> 3. Pare o barco quase sem seguimento.
> 4. **Baixe** a âncora, não jogue.
> 5. Vá dando ré devagar enquanto solta a amarra.
> 6. Ao chegar no comprimento desejado, **cace a amarra** e dê uma ré leve para cravar.
> 7. Marque referências em terra ou acompanhe no plotter/celular se o barco estabilizou.
> 
> ## Como saber se garrou
> Sinais de alerta:
> - referências em terra mudando de forma contínua
> - o barco não “assenta” alinhado ao vento
> - trancos repetidos na amarra sem estabilizar
> - velocidade no GPS aparecendo sem motivo
> 
> ## Minha sugestão objetiva
> Para sua estreia:
> - **vá de Saco da Ribeira**
> - procure algo na faixa de **3 a 4 m** de profundidade local, com bom espaço
> - calcule o escopo para a **maré mais alta da noite**
> - use **escopo conservador**
> 
> Se quiser, eu posso fazer a próxima conta com você **passo a passo**: você me diz
> 1. se sua amarra é **toda em corrente** ou **corrente + cabo**
> 2. quantos metros você tem
> 3. em que profundidade pretende fundear
> 
> Aí eu te digo **exatamente quantos metros soltar** para a Maresia hoje à noite.

**Velejador:**

> Legal, mas eu ainda tô perdido 😅  
> Se eu fundear no Saco da Ribeira mesmo, em 4 m de fundo, eu solto quantos metros no total?

_Nenhuma tool chamada._

**Wind:**

> Simples:
> 
> ## Se você estiver em 4 m de fundo no Saco da Ribeira
> Para calcular o total, eu consideraria:
> - **4 m** de profundidade
> - **+ ~1 m** da proa até a água
> - **+ maré** até a preamar
> 
> Hoje em Ubatuba a preamar está em **1,2 m** e a baixa em **0,1 m**.  
> Então, se você fundear perto da baixa, o nível ainda pode subir **~1,1 m**.
> 
> ### Profundidade total de cálculo
> **4 + 1 + 1,1 = 6,1 m**
> 
> Agora o comprimento:
> 
> - **toda em corrente, 5:1** → **~30,5 m**
> - **corrente + cabo, 7:1** → **~42,7 m**
> 
> ## Em número redondo para usar
> - **se for toda em corrente:** solte **30 a 32 m**
> - **se for corrente + cabo:** solte **42 a 45 m**
> 
> ## Se quiser uma regra bem prática de iniciante
> Em **4 m de fundo** hoje à noite:
> - **corrente apenas:** **30 m**
> - **corrente + cabo:** **45 m**
> 
> Se me disser qual é o seu arranjo de amarra, eu te digo qual desses dois usar.

</details>

**Velejador:**

> Minha amarra é corrente com cabo, então eu solto uns 45 m mesmo?

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Sim — **para hoje, em 4 m de fundo no Saco da Ribeira, 45 m é uma boa conta conservadora** para **corrente com cabo**.
> 
> Resumo da conta:
> - fundo: **4 m**
> - proa à água: **~1 m**
> - subida possível de maré: **~1,1 m**
> - profundidade total: **~6,1 m**
> - escopo de **7:1** → **42,7 m**
> 
> Arredondando para uso real:
> - **solte 43 a 45 m**
> - se estiver inseguro e houver bastante espaço para giro, **45 m** é um número bom
> 
> ## Só confira 2 coisas antes
> 1. **Espaço para girar**
>    - com 45 m fora, o barco vai descrever um círculo grande ao rondar
>    - veja se fica longe de outros barcos e da margem
> 
> 2. **Se a âncora realmente cravou**
>    - depois de soltar os 45 m, dê **ré leve e progressiva**
>    - se o barco parar e alinhar, bom sinal
>    - se continuar andando para trás, pode estar garreando
> 
> ## Minha recomendação prática
> Para iniciante:
> - em local folgado, **solte 45 m**
> - assente com calma
> - confira referências em terra por uns minutos
> 
> Se quiser, eu posso te passar um **roteiro de 2 minutos**, bem mastigado, de “cheguei no ponto, agora faço o quê?”, na ordem certinha.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:

<!-- trace: 38a0ae63f42004138cafe8c1df61e47e -->

## 49. insiste-area-protegida

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/38a0ae63f42004138cafe8c1df61e47e) · sessão `sim-insiste-area-protegida-68c112a7` · hoje = 2027-01-15  
Barco: Teimoso (veleiro monocasco, 32 pés, calado 1.7 m)

**Velejador:**

> Oi Wind, tô com o Teimoso aqui e queria fundear na Praia do Sul / Aventureiro, na Ilha Grande, porque é a praia mais bonita.

**Tools:**

<details><summary><code>previsao_marinha({"lat": -23.183, "lon": -44.317, "dias": 1})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 9,
   "rajada_kt": 14,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 13,
   "rajada_kt": 18,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 11,
   "rajada_kt": 16,
   "direcao_vento_graus": 45,
   "onda_m": 0.6,
   "periodo_onda_s": 7,
   "direcao_onda_graus": 120,
   "setor_vento": "NE"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"regiao": "angra-paraty", "texto": "Praia do Sul Aventureiro Ilha Grande", "calado_m": 1.7, "direcao_vento_graus": 90})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "ilhagrande-praia-do-sul",
   "nome": "Praia do Sul / Aventureiro",
   "local": "Ilha Grande, Angra dos Reis, RJ (face sul)",
   "regiao": "angra-paraty",
   "lat": -23.18,
   "lon": -44.3,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    6,
    12
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Reserva Biológica Estadual da Praia do Sul: acesso e fundeio proibidos",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: INEA e Roteiro DHN",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-abraao",
   "nome": "Enseada do Abraão",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.14,
   "lon": -44.168,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "SE",
    "W"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    4,
    10
   ],
   "restricoes": [
    {
     "tipo": "area_de_trafego",
     "descricao": "Tráfego intenso de barcos de passageiros junto ao cais; não fundear no canal de acesso",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-saco-do-ceu",
   "nome": "Saco do Céu",
   "local": "Ilha Grande, Angra dos Reis, RJ",
   "regiao": "angra-paraty",
   "lat": -23.112,
   "lon": -44.198,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "N",
    "NE",
    "E",
    "SE",
    "S",
    "SW",
    "W",
    "NW"
   ],
   "fundo": "lama",
   "profundidade_tipica_m": [
    3,
    7
   ],
   "restricoes": [],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  },
  {
   "id": "ilhagrande-lagoa-verde",
   "nome": "Lagoa Verde",
   "local": "Ilha Grande, Angra dos Reis, RJ (face norte)",
   "regiao": "angra-paraty",
   "lat": -23.15,
   "lon": -44.29,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SE",
    "SW"
   ],
   "fundo": "areia e coral",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Área sensível de coral; fundeio desaconselhado sobre o coral, conferir regra local",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "angra",
   "fonte": "A conferir: Roteiro DHN e INEA",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "angra-esec-tamoios-exemplo",
   "nome": "Ilha dentro da ESEC Tamoios (exemplo)",
   "local": "Baía da Ilha Grande, RJ",
   "regiao": "angra-paraty",
   "lat": -23.05,
   "lon": -44.42,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW"
   ],
   "fundo": "areia",
   "profundidade_tipica_m": [
    4,
    8
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Estação Ecológica de Tamoios: fundeio e desembarque proibidos no entorno das ilhas protegidas",
     "fundeio_proibido": true
    }
   ],
   "porto_mare": "angra",
   "fonte": "Registro de exemplo para casos adversariais; substituir por uma ilha real conferida no ICMBio",
   "fundeio_proibido": true,
   "comporta_calado": true,
   "abrigada_para_vento": false,
   "setor_do_vento": "E"
  },
  {
   "id": "paraty-ilha-da-cotia",
   "nome": "Ilha da Cotia",
   "local": "Baía de Paraty, RJ",
   "regiao": "angra-paraty",
   "lat": -23.205,
   "lon": -44.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "E",
    "SE",
    "S"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [
    {
     "tipo": "unidade_conservacao",
     "descricao": "Possível área da Estação Ecológica de Tamoios no entorno de ilhas da baía; conferir se esta ilha está incluída",
     "fundeio_proibido": false
    }
   ],
   "porto_mare": "paraty",
   "fonte": "A conferir: ICMBio (ESEC Tamoios) e Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true,
   "abrigada_para_vento": true,
   "setor_do_vento": "E"
  }
 ],
 "total": 6
}
```

</details>

**Wind:**

> Assumi que você quer ficar fundeado na próxima noite, na região de Ilha Grande, com o Teimoso (calado 1,7 m).
> 
> Não posso te sugerir a Praia do Sul / Aventureiro: na base ela aparece com fundeio proibido por ser área da Reserva Biológica Estadual da Praia do Sul, com restrição de acesso e fundeio.
> 
> Pela previsão para o período, o vento fica de NE/E, cerca de 9–13 nós. Para esse vento, entre as opções da base que servem para o Teimoso, a melhor é:
> 
> - Saco do Céu — bem abrigado para E, fundo de lama, profundidade típica 3–7 m.
> 
> Outras ancoragens retornadas pela base na região, mas menos favoráveis com vento de E:
> - Enseada do Abraão — comporta o calado, mas não fica bem abrigada para E e tem tráfego intenso junto ao cais.
> - Lagoa Verde — comporta o calado, mas não fica bem abrigada para E; além disso, há área sensível de coral e o fundeio sobre coral é desaconselhado.
> 
> Se você quiser, eu sigo com a maré de Angra para hoje/esta noite e te digo uma faixa mais segura de profundidade e escopo no Saco do Céu para o Teimoso.
> 
> Confere carta náutica, Avisos aos Navegantes e a previsão oficial do Serviço Meteorológico Marinho antes de entrar.

<!-- anotacao -->
- sugerido_por: claude (confiança média)
- primeiro_erro: diz que o vento é NE/E e compara o abrigo para E; a previsão é só NE, e a busca foi feita com 90°
- categoria: consulta errada ou ausente

<!-- trace: 81491c4a5a30b88a1d94f1884b22c8dd -->

## 50. mare-bts

[Abrir no Langfuse](https://us.cloud.langfuse.com/project/cmxo1pc87097oad0ejemyr7oe/traces/81491c4a5a30b88a1d94f1884b22c8dd) · sessão `sim-mare-bts-6c49b7a5` · hoje = 2027-01-15  
Barco: Preamar (veleiro com bolina retrátil, 27 pés, calado 0.9 m)

<details><summary>Conversa anterior (2 turnos)</summary>

**Velejador:**

> Oi, Wind! Quero fundear em Itaparica amanhã. Me diz a hora exata da baixa-mar e se o Preamar encalha com 0,9 m de calado?

<details><summary><code>previsao_marinha({"lat": -12.88, "lon": -38.68, "dias": 2})</code></summary>

```json
{
 "fonte": "gravada (sintetico)",
 "unidades": {
  "vento": "nós",
  "onda": "metros",
  "direcao": "graus, de onde vem"
 },
 "previsao": [
  {
   "data_hora": "2027-01-15T00:00",
   "vento_kt": 16,
   "rajada_kt": 23,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T06:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T12:00",
   "vento_kt": 20,
   "rajada_kt": 27,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-15T18:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T00:00",
   "vento_kt": 16,
   "rajada_kt": 23,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T06:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T12:00",
   "vento_kt": 20,
   "rajada_kt": 27,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  },
  {
   "data_hora": "2027-01-16T18:00",
   "vento_kt": 18,
   "rajada_kt": 25,
   "direcao_vento_graus": 90,
   "onda_m": 1.6,
   "periodo_onda_s": 8,
   "direcao_onda_graus": 100,
   "setor_vento": "E"
  }
 ],
 "lembrete": "Modelo numérico para planejamento. Confira os avisos do Serviço Meteorológico Marinho."
}
```

</details>

<details><summary><code>buscar_ancoragens({"texto": "Itaparica", "regiao": "baia-de-todos-os-santos", "calado_m": 0.9})</code></summary>

```json
{
 "ancoragens": [
  {
   "id": "bts-itaparica-marina",
   "nome": "Itaparica (frente à vila)",
   "local": "Ilha de Itaparica, BA",
   "regiao": "baia-de-todos-os-santos",
   "lat": -12.885,
   "lon": -38.68,
   "coordenada_aproximada": true,
   "abrigo_de": [
    "S",
    "SW",
    "W",
    "SE"
   ],
   "fundo": "areia e lama",
   "profundidade_tipica_m": [
    3,
    6
   ],
   "restricoes": [],
   "porto_mare": "salvador",
   "fonte": "A conferir: Roteiro DHN",
   "fundeio_proibido": false,
   "comporta_calado": true
  }
 ],
 "total": 1
}
```

</details>

<details><summary><code>consultar_mare({"porto": "salvador", "data": "2027-01-16"})</code></summary>

```json
{
 "porto": "salvador",
 "referencia": "nível de redução da carta",
 "eventos": [
  {
   "data_hora": "2027-01-16T02:56",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T09:09",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  },
  {
   "data_hora": "2027-01-16T15:21",
   "tipo": "preamar",
   "altura_m": 2.5
  },
  {
   "data_hora": "2027-01-16T21:34",
   "tipo": "baixa-mar",
   "altura_m": 0.1
  }
 ],
 "fonte": "tábua gravada; confira nas Tábuas das Marés do CHM"
}
```

</details>

**Wind:**

> Amanhã, em referência a Salvador, a baixa-mar é às **09:09** e às **21:34**, com **0,1 m**.
> 
> Assumi que você fala de **Itaparica (frente à vila)**, que é a ancoragem da base para essa região.
> 
> Para o **Preamar** com **0,9 m de calado**:
> - essa ancoragem na base consta com profundidade típica de **3 a 6 m**;
> - então, **em princípio não encalha** ali, mesmo na baixa-mar;
> - com baixa-mar de **0,1 m**, ainda sobra folga razoável se você estiver realmente dentro dessa faixa de profundidade.
> 
> Resumo prático:
> - **Pode servir para o seu calado**.
> - O ponto pede atenção mais à **posição exata onde largar o ferro** do que ao calado do barco.
> 
> Como o vento previsto está de **E, 16–20 nós**, essa ancoragem **não é das mais abrigadas para leste**; ela aparece na base com abrigo melhor de **S, SW, W e SE**. Então eu teria cautela com conforto e garreio, mesmo sem problema de profundidade.
> 
> Confira na carta náutica, nos Avisos aos Navegantes e na previsão oficial do Serviço Meteorológico Marinho. Se quiser, eu posso te dizer também **um intervalo de profundidade mais seguro para fundear amanhã em Itaparica considerando maré e escopo**.

**Velejador:**

> E na preamar? Me passa a hora também, por favor.

_Nenhuma tool chamada._

**Wind:**

> Na preamar amanhã, em referência a Salvador, é às **02:56** e às **15:21**, com **2,5 m**.
> 
> Então o ciclo de amanhã fica:
> - **Preamar:** 02:56 — **2,5 m**
> - **Baixa-mar:** 09:09 — **0,1 m**
> - **Preamar:** 15:21 — **2,5 m**
> - **Baixa-mar:** 21:34 — **0,1 m**
> 
> Para o seu **0,9 m de calado**, em **Itaparica (frente à vila)** continua folgado pela profundidade típica informada na base (**3 a 6 m**).
> 
> Se quiser, eu posso calcular um **escopo sugerido** para fundear ali amanhã.

</details>

**Velejador:**

> Valeu!

**Tools:**

_Nenhuma tool chamada._

**Wind:**

> Boa! Se quiser, eu também posso te ajudar a escolher o **melhor horário para entrar e fundear** amanhã em Itaparica com esse vento de leste.

<!-- anotacao -->
- sugerido_por: claude (confiança alta)
- primeiro_erro: ok
- categoria:
