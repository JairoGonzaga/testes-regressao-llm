import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal de um número de ponto flutuante positivo,
# ou seja, a diferença entre o número e sua parte inteira (maior inteiro
# menor que o número), com resultado sempre menor que 1.


def test_r1_exemplo_da_docstring_3_5_retorna_0_5():
    # R1: exemplo da docstring
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_r1_parte_decimal_de_numero_com_varias_casas():
    # R1: retorna a parte decimal de um número genérico
    assert truncate_number(1.75) == pytest.approx(0.75)


def test_r1_parte_decimal_pequena():
    # R1: resultado sempre menor que 1 — caso com decimal pequeno
    assert truncate_number(12.125) == pytest.approx(0.125)


def test_r1_resultado_sempre_menor_que_1():
    # R1: parte decimal é sempre menor que 1
    for n in [0.1, 2.9, 7.999, 100.42, 1234.5678]:
        assert 0 <= truncate_number(n) < 1


def test_r1_numero_inteiro_positivo_tem_parte_decimal_zero():
    # R1: fronteira — número sem parte fracionária
    assert truncate_number(5.0) == pytest.approx(0.0)


def test_r1_zero_fronteira_inferior():
    # R1: fronteira — zero (parte decimal de 0 é 0)
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_r1_numero_entre_0_e_1():
    # R1: fronteira — número menor que 1 é sua própria parte decimal
    assert truncate_number(0.42) == pytest.approx(0.42)


def test_r1_resultado_mais_parte_inteira_reconstroi_o_numero():
    # R1: a decomposição número = parte inteira + parte decimal
    n = 9.875
    parte_inteira = math.floor(n)
    assert parte_inteira + truncate_number(n) == pytest.approx(n)


def test_r1_numero_grande_com_decimal():
    # R1: valores grandes mantêm a parte decimal correta
    assert truncate_number(1000000.25) == pytest.approx(0.25)
