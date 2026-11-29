import pytest
from alvo import rolling_max


# R1 - Máximo acumulado (rolling maximum) até cada posição da sequência

def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert rolling_max([]) == []


def test_r1_elemento_unico_retorna_o_proprio_elemento():
    assert rolling_max([5]) == [5]


def test_r1_elemento_unico_zero():
    assert rolling_max([0]) == [0]


def test_r1_elemento_unico_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_valores_iguais():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_primeiro_elemento_e_o_maximo():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_ultimo_elemento_e_o_maximo():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]


def test_r1_maximo_no_meio():
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_r1_com_zeros():
    assert rolling_max([0, 0, 0]) == [0, 0, 0]


def test_r1_com_zero_seguido_de_positivo():
    assert rolling_max([0, 1, 0]) == [0, 1, 1]


def test_r1_com_negativos_todos():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_transicao_de_negativo_para_positivo():
    assert rolling_max([-2, -1, 0, 1]) == [-2, -1, 0, 1]


def test_r1_transicao_de_positivo_para_negativo():
    assert rolling_max([1, 0, -1, -2]) == [1, 1, 1, 1]


def test_r1_valores_limite_inteiros_grandes():
    grande = 10**18
    assert rolling_max([grande, grande + 1, grande]) == [grande, grande + 1, grande + 1]


def test_r1_valores_limite_negativos_grandes():
    pequeno = -(10**18)
    assert rolling_max([pequeno, pequeno - 1]) == [pequeno, pequeno]


def test_r1_comprimento_da_saida_igual_entrada():
    entrada = [4, 1, 7, 3, 9, 2]
    assert len(rolling_max(entrada)) == len(entrada)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_lista_nova():
    entrada = [1, 2, 3]
    saida = rolling_max(entrada)
    assert saida is not entrada


def test_r1_tipo_de_retorno_e_lista():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_resultado_nao_decrescente():
    saida = rolling_max([3, 1, 4, 1, 5, 9, 2, 6])
    assert all(saida[i] <= saida[i + 1] for i in range(len(saida) - 1))


def test_r1_resultado_cada_posicao_e_maximo_do_prefixo():
    entrada = [2, 7, 1, 8, 2, 8, 1, 8]
    esperado = [max(entrada[: i + 1]) for i in range(len(entrada))]
    assert rolling_max(entrada) == esperado


def test_r1_entrada_invalida_none_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_entrada_invalida_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max(5)


def test_r1_lista_com_none_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max([1, None, 3])
