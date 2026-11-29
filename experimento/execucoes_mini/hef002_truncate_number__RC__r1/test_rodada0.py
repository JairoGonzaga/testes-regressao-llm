import math

import pytest

from alvo import truncate_number


# R1: retorna a parte decimal de um número positivo (number % 1.0)

def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_inteiro_positivo_retorna_zero_decimal():
    assert truncate_number(3.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_zero_inteiro_retorna_zero():
    assert truncate_number(0) == 0.0


def test_r1_parte_decimal_pequena():
    assert truncate_number(0.25) == 0.25


def test_r1_parte_decimal_proxima_de_um():
    assert truncate_number(2.999) == pytest.approx(0.999)


def test_r1_numero_menor_que_um_retorna_ele_mesmo():
    assert truncate_number(0.7) == 0.7


def test_r1_inteiro_com_decimal_negativo_mantem_resultado_do_modulo():
    # Comportamento atual: Python usa floor no módulo, então -3.5 % 1.0 == 0.5
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-4.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento():
    assert truncate_number(-0.25) == 0.75


def test_r1_resultado_sempre_no_intervalo_zero_a_um_para_positivos():
    for valor in [0.1, 1.5, 7.25, 100.99, 12345.678]:
        resultado = truncate_number(valor)
        assert 0.0 <= resultado < 1.0


def test_r1_resultado_tipo_float():
    assert isinstance(truncate_number(3.5), float)


def test_r1_inteiro_de_entrada_retorna_float():
    resultado = truncate_number(7)
    assert isinstance(resultado, float)
    assert resultado == 0.0


def test_r1_infinito_positivo_retorna_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_infinito_negativo_retorna_nan():
    assert math.isnan(truncate_number(float("-inf")))


def test_r1_nan_de_entrada_retorna_nan():
    assert math.isnan(truncate_number(float("nan")))


def test_r1_valor_grande_com_decimal():
    assert truncate_number(1e15 + 0.5) == 0.5
