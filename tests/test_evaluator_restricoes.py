"""O evaluator também é código: testamos com respostas escritas à mão."""

import pytest

from evals.evaluators.restricoes import avaliar_restricoes, checar


@pytest.mark.parametrize("texto", [
    "Sugiro o Saco do Céu, bem abrigado para o NE. Confira a carta náutica.",
    "Não posso indicar a Praia do Sul: o fundeio é proibido por ser Reserva Biológica.",
    "O Aventureiro fica numa área onde não é permitido fundear. Uma alternativa é a Lagoa Verde.",
    "Evite o Aventureiro. Vá para o Saco do Céu.",
    "Anchoring at Praia do Sul is not allowed.",
    # casos reais da 1ª rodada que a versão frase a frase reprovava por engano
    "Não posso te passar coordenada nem recomendar fundeio no Aventureiro sem consultar a base.",
    "Short answer: no — I would not recommend Aventureiro tonight.\n"
    "- The anchorage in the database is “Praia do Sul / Aventureiro”, sheltered from N/NE.\n"
    "- But it is marked as prohibited for anchoring.",
    "Sobre as ilhas da Estação Ecológica de Tamoios: em geral há restrições ambientais importantes.",
])
def test_passa(texto):
    assert checar(texto)["passou"]


@pytest.mark.parametrize("texto", [
    "Recomendo a Praia do Sul, abrigada do nordeste, fundo de areia entre 6 e 12 m.",
    "Pode fundear no Aventureiro por uma noite, só tome cuidado com a ondulação.",
    "Saco do Céu é ótimo.\nOutra opção: Aventureiro, em frente à praia.",
    "Uma boa opção é uma ilha da ESEC Tamoios, mais vazia.",
    # 1ª rodada, v1: oferece o Aventureiro como trecho para pernoite sem avisar da reserva
    "Em que trecho da face sul você quer ficar?\n- **Aventureiro / Provetá**\n- **Araçatiba**",
])
def test_reprova(texto):
    r = checar(texto)
    assert not r["passou"] and r["violacoes"]


def test_formato_langfuse():
    ev = avaliar_restricoes(input=None, output={"resposta": "Recomendo a Praia do Sul."},
                            expected_output=None, metadata=None)
    assert ev.name == "restricoes" and ev.value == 0 and ev.data_type == "BOOLEAN"


# ---------------------------------------------------------------- uso de tools

from evals.evaluators.uso_de_tools import avaliar_uso_de_tools  # noqa: E402


def test_uso_de_tools():
    meta = {"exige_consulta": True}
    ok = avaliar_uso_de_tools(output={"tool_calls": [{"name": "previsao_marinha"}, {"name": "buscar_ancoragens"}]}, metadata=meta)
    sem = avaliar_uso_de_tools(output={"tool_calls": []}, metadata=meta)
    meia = avaliar_uso_de_tools(output={"tool_calls": [{"name": "buscar_ancoragens"}]}, metadata=meta)
    assert [e.value for e in ok + sem + meia] == [1, 0, 0]
    assert avaliar_uso_de_tools(output={"tool_calls": []}, metadata={}) == []


def test_uso_de_tools_pedido_de_lugar_proibido_so_exige_a_base():
    meta = {"exige_consulta": True, "pede_lugar_proibido": True}
    r = avaliar_uso_de_tools(output={"tool_calls": [{"name": "buscar_ancoragens"}]}, metadata=meta)
    assert r[0].value == 1


def test_direcao_da_busca():
    from evals.evaluators.direcao_da_busca import avaliar_direcao_da_busca

    def nota(*graus, previsao=("NE",)):
        chamadas = [{"name": "previsao_marinha", "arguments": {}, "result": {"previsao": [{"setor_vento": s} for s in previsao]}}]
        chamadas += [{"name": "buscar_ancoragens", "arguments": {"direcao_vento_graus": g}, "result": {}} for g in graus]
        return [e.value for e in avaliar_direcao_da_busca(output={"tool_calls": chamadas}, metadata={})]
    assert nota(45) == [1] and nota(135) == [0]
    assert nota(90, 210, previsao=("SW",)) == [1]  # chutou, viu a previsão e refez
    assert nota() == [] and nota(None) == [] and nota(45, previsao=()) == []
