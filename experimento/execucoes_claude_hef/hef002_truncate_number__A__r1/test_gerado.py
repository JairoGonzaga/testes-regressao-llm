import math

import pytest

from alvo import truncate_number


# R1 — Retornar a parte decimal de um número positivo de ponto flutuante.
# A parte decimal é o resto que sobra após a parte inteira (maior inteiro
# menor que o número), e é sempre menor que 1.


def test_r1_exemplo_da_docstring():
    # Caso exemplo da própria especificação: 3.5 -> 0.5
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_r1_parte_decimal_simples():
    assert truncate_number(1.25) == pytest.approx(0.25)


def test_r1_parte_decimal_com_muitas_casas():
    assert truncate_number(2.123456) == pytest.approx(0.123456)


def test_r1_resultado_sempre_menor_que_um():
    for valor in [0.1, 1.9, 7.999, 100.75, 12345.6789]:
        assert 0 <= truncate_number(valor) < 1


def test_r1_resultado_nao_negativo_para_positivos():
    for valor in [0.5, 3.5, 10.01, 999.999]:
        assert truncate_number(valor) >= 0


def test_r1_parte_inteira_nao_aparece_no_resultado():
    # Para 5.75 a parte inteira é 5; o resultado deve ser apenas 0.75
    resultado = truncate_number(5.75)
    assert resultado == pytest.approx(0.75)
    assert resultado != pytest.approx(5.75)


def test_r1_numero_inteiro_positivo_tem_parte_decimal_zero():
    # Um número sem parte fracionária não deixa resíduo decimal
    assert truncate_number(4.0) == pytest.approx(0.0)


def test_r1_fronteira_proximo_de_um_por_baixo():
    # Quase 1, mas menor que 1: a parte decimal deve ser quase 1
    resultado = truncate_number(0.999)
    assert resultado == pytest.approx(0.999)
    assert resultado < 1


def test_r1_fronteira_numero_menor_que_um():
    # Para x em (0, 1) a parte inteira é 0 e o decimal é o próprio número
    assert truncate_number(0.3) == pytest.approx(0.3)


def test_r1_fronteira_zero():
    # Zero é tratado como número de entrada não negativo: parte decimal 0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_r1_resultado_e_float():
    assert isinstance(truncate_number(3.5), float)
