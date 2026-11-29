import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal (number % 1.0)

def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_inteiro_positivo_retorna_zero():
    assert truncate_number(3.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_menor_que_um_retorna_o_proprio_valor():
    assert truncate_number(0.25) == 0.25


def test_r1_valor_fracionario_com_inteiro_maior():
    assert truncate_number(12.75) == 0.75


def test_r1_valor_proximo_de_um_abaixo():
    assert truncate_number(0.999) == pytest.approx(0.999)


def test_r1_valor_logo_acima_de_um():
    assert truncate_number(1.001) == pytest.approx(0.001)


def test_r1_um_retorna_zero():
    assert truncate_number(1.0) == 0.0


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for valor in [0.1, 1.9, 7.333, 100.0001, 12345.6789]:
        resultado = truncate_number(valor)
        assert 0.0 <= resultado < 1.0


def test_r1_inteiro_grande_retorna_zero():
    assert truncate_number(1e15) == 0.0


def test_r1_valor_grande_com_fracao():
    assert truncate_number(1e6 + 0.5) == pytest.approx(0.5)


# Comportamento do código atual para entradas fora do domínio descrito
# (número negativo): number % 1.0 usa a semântica de módulo do Python,
# então o resultado é sempre não negativo e menor que 1.

def test_r1_negativo_retorna_parte_positiva_do_modulo():
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-3.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento():
    assert truncate_number(-0.25) == 0.75


def test_r1_negativo_zero_retorna_zero():
    assert truncate_number(-0.0) == 0.0


# Casos limite de ponto flutuante

def test_r1_infinito_positivo_retorna_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_infinito_negativo_retorna_nan():
    assert math.isnan(truncate_number(float("-inf")))


def test_r1_nan_retorna_nan():
    assert math.isnan(truncate_number(float("nan")))


def test_r1_menor_double_positivo_normal():
    assert truncate_number(5e-324) == 5e-324


def test_r1_tipo_de_retorno_e_float_para_entrada_float():
    assert isinstance(truncate_number(2.5), float)


def test_r1_entrada_inteira_retorna_float():
    resultado = truncate_number(4)
    assert isinstance(resultado, float)
    assert resultado == 0.0
