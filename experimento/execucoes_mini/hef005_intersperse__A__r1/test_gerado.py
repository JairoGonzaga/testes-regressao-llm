import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista `numbers`.

def test_r1_lista_vazia_retorna_lista_vazia():
    # R1: exemplo da docstring — lista vazia não tem pares consecutivos
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring_tres_elementos():
    # R1: exemplo da docstring
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_um_elemento_nao_recebe_delimitador():
    # R1: sem dois elementos consecutivos, nenhum delimitador é inserido
    assert intersperse([7], 4) == [7]


def test_r1_dois_elementos_recebem_um_delimitador_entre_eles():
    # R1: exatamente um par consecutivo, portanto exatamente um delimitador
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_r1_delimitador_nao_aparece_nas_extremidades():
    # R1: o delimitador é inserido apenas *entre* elementos consecutivos
    resultado = intersperse([5, 6, 7, 8], 0)
    assert resultado[0] == 5
    assert resultado[-1] == 8


def test_r1_quantidade_de_delimitadores_e_n_menos_um():
    # R1: para n elementos existem n-1 pares consecutivos
    numbers = [10, 20, 30, 40, 50]
    resultado = intersperse(numbers, -1)
    assert resultado.count(-1) == len(numbers) - 1


def test_r1_ordem_original_dos_elementos_e_preservada():
    # R1: remover os delimitadores deve restaurar a lista original
    numbers = [3, 1, 4, 1, 5]
    delimitador = 99
    resultado = intersperse(numbers, delimitador)
    assert resultado[::2] == numbers


def test_r1_posicoes_impares_sao_o_delimitador():
    # R1: o delimitador ocupa todas as posições ímpares do resultado
    numbers = [1, 2, 3, 4]
    resultado = intersperse(numbers, 7)
    assert resultado[1::2] == [7] * (len(numbers) - 1)


def test_r1_delimitador_negativo():
    # R1: o delimitador é um inteiro qualquer, inclusive negativo
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_r1_delimitador_zero():
    # R1: zero é um inteiro válido como delimitador
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_elementos_repetidos_sao_preservados():
    # R1: a operação não remove nem altera elementos repetidos da lista
    assert intersperse([2, 2, 2], 8) == [2, 8, 2, 8, 2]


def test_r1_lista_de_entrada_nao_e_modificada():
    # R1: a entrada não deve ser alterada pela função
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]
