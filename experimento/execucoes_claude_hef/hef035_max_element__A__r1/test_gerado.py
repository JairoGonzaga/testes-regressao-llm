import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista (exemplos da docstring)

def test_r1_exemplo_docstring_lista_simples():
    # R1: exemplo da docstring com lista de inteiros positivos
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_lista_mista():
    # R1: exemplo da docstring com negativos, zero e repetições
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_maximo_no_inicio():
    # R1: o maior elemento está na primeira posição
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_fim():
    # R1: o maior elemento está na última posição
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio():
    # R1: o maior elemento está no meio da lista
    assert max_element([1, 10, 3]) == 10


def test_r1_todos_negativos():
    # R1: o maior elemento é o negativo de menor módulo
    assert max_element([-10, -3, -5, -1, -7]) == -1


def test_r1_mistura_negativos_e_positivos():
    # R1: o máximo é positivo mesmo com muitos negativos
    assert max_element([-100, -50, 0, 7, -3]) == 7


def test_r1_elemento_unico():
    # R1: lista com um único elemento retorna esse elemento
    assert max_element([42]) == 42


def test_r1_elemento_unico_negativo():
    # R1: lista com um único elemento negativo retorna esse elemento
    assert max_element([-42]) == -42


def test_r1_elementos_repetidos():
    # R1: elementos repetidos do máximo retornam o valor máximo
    assert max_element([4, 9, 9, 2, 9]) == 9


def test_r1_todos_iguais():
    # R1: lista com valores idênticos retorna o próprio valor
    assert max_element([5, 5, 5, 5]) == 5


def test_r1_zero_como_maximo():
    # R1: zero é o máximo quando todos os demais são negativos
    assert max_element([-4, -2, 0, -9]) == 0


def test_r1_nao_modifica_a_lista():
    # R1: a operação de obter o máximo não deve alterar a lista de entrada
    entrada = [3, 1, 4, 1, 5]
    copia = list(entrada)
    max_element(entrada)
    assert entrada == copia
