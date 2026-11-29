import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal (number % 1.0) de um float.


def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_parte_decimal_de_numero_com_fracao_pequena():
    assert truncate_number(1.25) == 0.25


def test_r1_parte_decimal_de_numero_com_fracao_grande():
    assert truncate_number(7.9) == pytest.approx(0.9)


def test_r1_inteiro_positivo_retorna_zero():
    assert truncate_number(4.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_numero_menor_que_um_retorna_ele_mesmo():
    assert truncate_number(0.75) == 0.75


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for valor in [0.1, 2.7, 10.99, 123.456]:
        assert 0.0 <= truncate_number(valor) < 1.0


def test_r1_inteiro_valor_limite_logo_abaixo_de_inteiro():
    assert truncate_number(2.9999999) == pytest.approx(0.9999999)


def test_r1_valor_limite_exatamente_um():
    assert truncate_number(1.0) == 0.0


def test_r1_valor_limite_logo_acima_de_inteiro():
    assert truncate_number(5.0000001) == pytest.approx(0.0000001)


# R1 — Entradas negativas (o código usa módulo Python, sem tratamento especial).


def test_r1_negativo_com_fracao_usa_modulo_python():
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-4.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento():
    assert truncate_number(-0.25) == 0.75


def test_r1_negativo_com_parte_inteira_nao_nula():
    assert truncate_number(-7.9) == pytest.approx(0.1)


# R1 — Casos especiais de ponto flutuante.


def test_r1_infinito_positivo_retorna_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_infinito_negativo_retorna_nan():
    assert math.isnan(truncate_number(float("-inf")))


def test_r1_nan_retorna_nan():
    assert math.isnan(truncate_number(float("nan")))


# R1 — Entradas inválidas (tipos não numéricos).


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])
