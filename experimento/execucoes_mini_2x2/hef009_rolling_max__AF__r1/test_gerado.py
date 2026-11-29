import pytest
from alvo import rolling_max


# R1 — Para cada posição, o resultado é o máximo acumulado dos elementos
# encontrados até aquele momento na sequência.

def test_r1_exemplo_da_docstring():
    # Caso de referência explícito na especificação.
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_sequencia_crescente_retorna_os_proprios_valores():
    # Cada novo elemento é o novo máximo acumulado.
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    # O máximo acumulado nunca diminui: permanece o primeiro (maior) valor.
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_maximo_no_meio_da_sequencia():
    assert rolling_max([3, 1, 4, 1, 5, 9, 2, 6]) == [3, 3, 4, 4, 5, 9, 9, 9]


def test_r1_valores_repetidos_iguais():
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_r1_negativos_e_zero():
    assert rolling_max([-3, -1, -4, 0, -2]) == [-3, -1, -1, 0, 0]


def test_r1_elemento_unico_retorna_lista_com_o_proprio_elemento():
    # Fronteira: a lista de tamanho 1 é o menor caso não vazio.
    assert rolling_max([42]) == [42]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: lista vazia não possui máximos acumulados.
    assert rolling_max([]) == []


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    numbers = [2, 8, 1, 9, 3]
    result = rolling_max(numbers)
    assert len(result) == len(numbers)


def test_r1_primeiro_elemento_do_resultado_e_o_primeiro_da_entrada():
    numbers = [-10, 5, 2]
    assert rolling_max(numbers)[0] == numbers[0]


def test_r1_resultado_nunca_decresce():
    numbers = [4, 1, 6, 2, 8, 3, 9, 0]
    result = rolling_max(numbers)
    assert all(result[i] <= result[i + 1] for i in range(len(result) - 1))


def test_r1_ultimo_elemento_do_resultado_e_o_maximo_global():
    numbers = [1, 9, 3, 7, 2]
    assert rolling_max(numbers)[-1] == max(numbers)
