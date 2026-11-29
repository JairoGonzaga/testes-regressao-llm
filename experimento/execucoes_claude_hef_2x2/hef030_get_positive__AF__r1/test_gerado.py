import pytest

from alvo import get_positive


# R1 — Retornar apenas os números positivos da lista, preservando a ordem.

def test_r1_exemplo_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_somente_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_somente_positivos_retorna_todos():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_zero_nao_e_positivo():
    assert get_positive([0]) == []
    assert get_positive([0, 0, 0]) == []


def test_r1_zero_removido_entre_positivos_e_negativos():
    assert get_positive([-1, 0, 1]) == [1]


def test_r1_fronteira_menor_inteiro_positivo():
    assert get_positive([-1, 1]) == [1]


def test_r1_preserva_ordem_original_e_duplicatas():
    assert get_positive([3, 1, 3, 2, 1]) == [3, 1, 3, 2, 1]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -4, 5]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_numeros_decimais_positivos():
    assert get_positive([-0.5, 0.5, 2.75, -3.0]) == [0.5, 2.75]


def test_r1_lista_com_um_elemento_positivo():
    assert get_positive([7]) == [7]


def test_r1_lista_com_um_elemento_negativo():
    assert get_positive([-7]) == []
