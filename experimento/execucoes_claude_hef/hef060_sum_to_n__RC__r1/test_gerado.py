"""Testes de regressão para sum_to_n.

Fixam o comportamento atual (correto e em produção) de sum_to_n:
soma dos inteiros de 1 a n, implementada como sum(range(n + 1)).
"""

import pytest

from alvo import sum_to_n


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_1():
    assert sum_to_n(1) == 1


# R1 — Valor-limite inferior: n = 0 (range(1) é vazio -> soma 0)


def test_r1_limite_n_zero_retorna_zero():
    assert sum_to_n(0) == 0


def test_r1_limite_n_um_menos_que_um_do_primeiro_exemplo():
    # n = 1 é o menor valor com soma não trivial; n = 0 é o limite inferior
    assert sum_to_n(1) == 1
    assert sum_to_n(0) == 0


# R1 — Valores pequenos (fronteira da sequência)


@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 1),
        (2, 3),
        (3, 6),
        (4, 10),
        (5, 15),
        (6, 21),
        (7, 28),
        (8, 36),
        (9, 45),
        (10, 55),
    ],
)
def test_r1_valores_pequenos(n, esperado):
    assert sum_to_n(n) == esperado


# R1 — Valores maiores


@pytest.mark.parametrize(
    "n, esperado",
    [
        (11, 66),
        (20, 210),
        (50, 1275),
        (99, 4950),
        (100, 5050),
        (101, 5151),
        (1000, 500500),
    ],
)
def test_r1_valores_grandes(n, esperado):
    assert sum_to_n(n) == esperado


# R1 — Fórmula fechada n*(n+1)/2 como propriedade de regressão


@pytest.mark.parametrize("n", [0, 1, 2, 7, 13, 64, 250, 999])
def test_r1_propriedade_formula_gauss(n):
    assert sum_to_n(n) == n * (n + 1) // 2


# R1 — Tipo de retorno (int, sem arredondamento ou conversão)


@pytest.mark.parametrize("n", [0, 1, 5, 100])
def test_r1_retorno_e_inteiro(n):
    resultado = sum_to_n(n)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


# R1 — Entradas inválidas: comportamento atual do código


def test_r1_entrada_negativa_retorna_zero():
    # range(n + 1) com n < 0 é vazio, logo sum() devolve 0
    assert sum_to_n(-1) == 0


@pytest.mark.parametrize("n", [-2, -10, -100])
def test_r1_entradas_negativas_retornam_zero(n):
    assert sum_to_n(n) == 0


def test_r1_limite_negativo_menos_um_e_zero_fica_em_zero():
    assert sum_to_n(-1) == 0
    assert sum_to_n(0) == 0


def test_r1_entrada_float_levanta_type_error():
    # range() não aceita float: o código atual levanta TypeError
    with pytest.raises(TypeError):
        sum_to_n(3.0)


def test_r1_entrada_float_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(2.5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n("10")
