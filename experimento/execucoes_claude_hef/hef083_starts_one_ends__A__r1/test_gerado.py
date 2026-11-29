import pytest
from alvo import starts_one_ends


# R1 — Para n inteiro positivo, retorna a quantidade de inteiros positivos
# de n dígitos que começam OU terminam com o dígito 1.
#
# Derivação dos valores esperados:
# - Total de n-dígitos que começam com 1: 10^(n-1)
# - Total de n-dígitos que terminam com 1: 9 * 10^(n-2)  (para n >= 2)
# - Total que começam E terminam com 1: 10^(n-2)         (para n >= 2)
# - Resultado = começam + terminam - ambos
#   * n == 1: o único número de 1 dígito que começa/termina com 1 é "1" -> 1


def test_r1_n1_retorna_1():
    # n=1: o único número de 1 dígito que começa ou termina com 1 é 1.
    assert starts_one_ends(1) == 1


def test_r1_n2_retorna_19():
    # n=2: começam com 1 -> 10 (10..19); terminam com 1 -> 9 (11,21,...,91);
    # ambos -> 1 (11). Total = 10 + 9 - 1 = 18.
    assert starts_one_ends(2) == 18


def test_r1_n3_formula_geral():
    # n=3: começam com 1 -> 100; terminam com 1 -> 90; ambos -> 10.
    # Total = 100 + 90 - 10 = 180.
    assert starts_one_ends(3) == 180


def test_r1_n4_formula_geral():
    # n=4: começam -> 1000; terminam -> 900; ambos -> 100. Total = 1800.
    assert starts_one_ends(4) == 1800


def test_r1_n5_formula_geral():
    # n=5: começam -> 10000; terminam -> 9000; ambos -> 1000. Total = 18000.
    assert starts_one_ends(5) == 18000


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_r1_formula_fechada_para_n_maior_que_1(n):
    # Para n >= 2: 10^(n-1) + 9*10^(n-2) - 10^(n-2) = 10^(n-1) + 8*10^(n-2)
    esperado = 10 ** (n - 1) + 8 * 10 ** (n - 2)
    assert starts_one_ends(n) == esperado
