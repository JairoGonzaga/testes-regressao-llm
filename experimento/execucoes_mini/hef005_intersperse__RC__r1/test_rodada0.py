import pytest
from alvo import intersperse


# R1 - Caminho: lista vazia (if not numbers -> return [])

def test_r1_lista_vazia_retorna_lista_vazia():
    assert intersperse([], 4) == []


def test_r1_lista_vazia_com_delimitador_zero():
    assert intersperse([], 0) == []


def test_r1_lista_vazia_com_delimitador_negativo():
    assert intersperse([], -7) == []


# R1 - Caminho: lista com um único elemento (laço não executa, apenas append do último)

def test_r1_um_elemento_nao_insere_delimitador():
    assert intersperse([5], 4) == [5]


def test_r1_um_elemento_zero():
    assert intersperse([0], 9) == [0]


def test_r1_um_elemento_negativo():
    assert intersperse([-3], 1) == [-3]


# R1 - Caminho: dois elementos (laço executa uma vez)

def test_r1_dois_elementos_insere_um_delimitador():
    assert intersperse([1, 2], 4) == [1, 4, 2]


# R1 - Caminho: três ou mais elementos (exemplo da docstring)

def test_r1_exemplo_da_docstring():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_quatro_elementos():
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]


def test_r1_muitos_elementos_tamanho_resultado():
    numbers = list(range(100))
    result = intersperse(numbers, -1)
    assert len(result) == 2 * len(numbers) - 1
    assert result[0::2] == numbers
    assert result[1::2] == [-1] * (len(numbers) - 1)


# R1 - Valores-limite do delimitador

def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -4) == [1, -4, 2, -4, 3]


def test_r1_delimitador_igual_a_elemento():
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


# R1 - Valores-limite dos elementos

def test_r1_elementos_zero():
    assert intersperse([0, 0, 0], 7) == [0, 7, 0, 7, 0]


def test_r1_elementos_negativos():
    assert intersperse([-1, -2, -3], 0) == [-1, 0, -2, 0, -3]


def test_r1_elementos_mistos_com_sinal():
    assert intersperse([-1, 0, 1], 5) == [-1, 5, 0, 5, 1]


# R1 - Ordem preservada e não-mutação da entrada

def test_r1_preserva_ordem_dos_elementos():
    assert intersperse([3, 1, 2], 9) == [3, 9, 1, 9, 2]


def test_r1_nao_altera_lista_de_entrada():
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]


def test_r1_retorna_nova_lista():
    numbers = [1, 2, 3]
    result = intersperse(numbers, 4)
    assert result is not numbers


# R1 - Entradas com tipos não inteiros (comportamento atual: o código não valida)

def test_r1_delimitador_float_e_aceito_sem_validacao():
    assert intersperse([1, 2], 0.5) == [1, 0.5, 2]


def test_r1_lista_de_strings_e_aceita_sem_validacao():
    assert intersperse(["a", "b"], "-") == ["a", "-", "b"]


