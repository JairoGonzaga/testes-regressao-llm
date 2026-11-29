import pytest

from alvo import common


# R1 — Retorna elementos comuns aos dois lists, sem repetição e em ordem crescente.

def test_r1_exemplo_da_docstring_1():
    # Exemplo 1 da docstring: interseção ordenada e sem duplicatas
    resultado = common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    assert resultado == [1, 5, 653]


def test_r1_exemplo_da_docstring_2():
    # Exemplo 2 da docstring
    resultado = common([5, 3, 2, 8], [3, 2])
    assert resultado == [2, 3]


def test_r1_resultado_sem_duplicatas_mesmo_com_repeticao_na_entrada():
    # Elementos repetidos em ambas as listas devem aparecer uma única vez
    resultado = common([2, 2, 2, 3, 3], [3, 3, 2, 2])
    assert resultado == [2, 3]


def test_r1_resultado_ordenado_crescente():
    # A ordem do resultado independe da ordem das listas de entrada
    resultado = common([9, 1, 5], [5, 9, 1])
    assert resultado == [1, 5, 9]


def test_r1_sem_elementos_comuns_retorna_lista_vazia():
    # Sem interseção, o resultado deve ser uma lista vazia
    resultado = common([1, 2, 3], [4, 5, 6])
    assert resultado == []


def test_r1_listas_identicas_retornam_elementos_unicos_ordenados():
    resultado = common([3, 1, 2, 1], [1, 2, 3, 3])
    assert resultado == [1, 2, 3]


def test_r1_uma_lista_vazia_retorna_lista_vazia():
    # Valor-limite: lista vazia em uma das entradas
    assert common([], [1, 2, 3]) == []
    assert common([1, 2, 3], []) == []


def test_r1_ambas_listas_vazias_retornam_lista_vazia():
    # Valor-limite: ambas vazias
    assert common([], []) == []


def test_r1_um_unico_elemento_comum():
    # Valor-limite: apenas um elemento em comum
    assert common([7], [7]) == [7]
    assert common([1, 7, 9], [7]) == [7]


def test_r1_listas_com_um_elemento_diferente():
    # Valor-limite: listas de um elemento sem interseção
    assert common([1], [2]) == []


def test_r1_resultado_e_do_tipo_list():
    resultado = common([1, 2], [2, 3])
    assert isinstance(resultado, list)


def test_r1_numeros_negativos_e_zero():
    resultado = common([-3, 0, 2, -1], [0, -3, 5])
    assert resultado == [-3, 0]
