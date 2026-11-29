import pytest
from alvo import rolling_max


# R1 - Máximo acumulado (rolling maximum) até cada posição da sequência


def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert rolling_max([]) == []


def test_r1_um_unico_elemento_retorna_o_proprio_elemento():
    assert rolling_max([5]) == [5]


def test_r1_um_unico_elemento_zero():
    assert rolling_max([0]) == [0]


def test_r1_um_unico_elemento_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_todos_iguais():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_novo_maximo_no_meio():
    assert rolling_max([1, 5, 2, 3]) == [1, 5, 5, 5]


def test_r1_maximo_no_final():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]


def test_r1_primeiro_elemento_eh_o_maior():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_todos_negativos():
    assert rolling_max([-5, -3, -8, -1, -4]) == [-5, -3, -3, -1, -1]


def test_r1_zero_e_negativos():
    assert rolling_max([0, -1, -2, 0]) == [0, 0, 0, 0]


def test_r1_negativo_seguido_de_positivo():
    assert rolling_max([-10, 5, -3]) == [-10, 5, 5]


def test_r1_positivo_seguido_de_negativo():
    assert rolling_max([5, -10, 3]) == [5, 5, 5]


def test_r1_valores_grandes():
    assert rolling_max([10**9, 10**12, 10**6]) == [10**9, 10**12, 10**12]


def test_r1_valores_extremos_de_inteiro_negativo_e_positivo():
    assert rolling_max([-10**18, 10**18, 0]) == [-10**18, 10**18, 10**18]


def test_r1_repeticao_do_maximo_nao_altera_resultado():
    assert rolling_max([2, 2, 1, 2, 3, 3]) == [2, 2, 2, 2, 3, 3]


def test_r1_comprimento_da_saida_igual_a_entrada():
    entrada = [4, 1, 7, 2, 9, 0]
    saida = rolling_max(entrada)
    assert len(saida) == len(entrada)


def test_r1_retorna_lista_nova_nao_altera_entrada():
    entrada = [1, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorno_eh_do_tipo_list():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_chamadas_independentes_nao_compartilham_estado():
    assert rolling_max([9, 1]) == [9, 9]
    assert rolling_max([1, 9]) == [1, 9]
    assert rolling_max([]) == []


def test_r1_entrada_invalida_none_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_entrada_invalida_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max(5)


def test_r1_elemento_nao_comparavel_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max([1, "a", 2])
