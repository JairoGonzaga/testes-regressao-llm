import pytest

from alvo import add


# R1 — Somar dois números x e y (exemplos da docstring)

def test_r1_add_exemplo_2_3():
    assert add(2, 3) == 5


def test_r1_add_exemplo_5_7():
    assert add(5, 7) == 12


# R1 — Casos adicionais derivados da regra de somar dois números

def test_r1_add_zeros():
    assert add(0, 0) == 0


def test_r1_add_zero_a_esquerda():
    assert add(0, 9) == 9


def test_r1_add_zero_a_direita():
    assert add(9, 0) == 9


def test_r1_add_negativos():
    assert add(-4, -6) == -10


def test_r1_add_positivo_e_negativo():
    assert add(10, -3) == 7


def test_r1_add_negativo_e_positivo_resultado_negativo():
    assert add(-10, 3) == -7


def test_r1_add_comutativa():
    assert add(4, 11) == add(11, 4)


def test_r1_add_inteiros_grandes():
    assert add(10**18, 10**18) == 2 * 10**18
