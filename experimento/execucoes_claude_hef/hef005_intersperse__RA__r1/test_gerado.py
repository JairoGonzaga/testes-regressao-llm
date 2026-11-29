import pytest
from alvo import intersperse


# R1 - Caminho: lista vazia (if not numbers -> return [])

def test_r1_lista_vazia_retorna_lista_vazia():
    assert intersperse([], 4) == []


def test_r1_lista_vazia_com_delimitador_zero():
    assert intersperse([], 0) == []


def test_r1_lista_vazia_com_delimitador_negativo():
    assert intersperse([], -7) == []


# R1 - Caminho: lista com um elemento (laço não executa, apenas append do último)

def test_r1_um_elemento_nao_insere_delimitador():
    assert intersperse([1], 4) == [1]


def test_r1_um_elemento_zero():
    assert intersperse([0], 4) == [0]


def test_r1_um_elemento_negativo():
    assert intersperse([-5], 9) == [-5]


# R1 - Caminho: lista com dois elementos (um delimitador)

def test_r1_dois_elementos_insere_um_delimitador():
    assert intersperse([1, 2], 4) == [1, 4, 2]


# R1 - Caminho: lista com três ou mais elementos (exemplo da docstring)

def test_r1_exemplo_docstring_tres_elementos():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_quatro_elementos():
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]


def test_r1_muitos_elementos_comprimento_resultado():
    numbers = list(range(10))
    result = intersperse(numbers, 99)
    assert len(result) == 2 * len(numbers) - 1
    assert result == [0, 99, 1, 99, 2, 99, 3, 99, 4, 99, 5, 99, 6, 99, 7, 99, 8, 99, 9]


# R1 - Valores-limite do delimitador

def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_r1_delimitador_igual_a_elemento():
    assert intersperse([2, 2, 2], 2) == [2, 2, 2, 2, 2]


# R1 - Valores-limite dos elementos

def test_r1_elementos_zero_e_negativos():
    assert intersperse([0, -1, -2], 5) == [0, 5, -1, 5, -2]


def test_r1_elementos_grandes():
    assert intersperse([10**9, 10**12], 7) == [10**9, 7, 10**12]


# R1 - Comportamento de identidade e não mutação da entrada

def test_r1_nao_modifica_lista_de_entrada():
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]


def test_r1_retorna_nova_lista():
    numbers = [1, 2, 3]
    result = intersperse(numbers, 4)
    assert result is not numbers


def test_r1_lista_vazia_retorna_nova_lista():
    numbers = []
    result = intersperse(numbers, 4)
    assert result is not numbers
    assert result == []


# R1 - Tipos de retorno

def test_r1_retorno_e_lista():
    assert isinstance(intersperse([1, 2, 3], 4), list)


def test_r1_retorno_vazio_e_lista():
    assert isinstance(intersperse([], 4), list)
