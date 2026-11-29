import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal (number % 1.0) do número.


def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_inteiro_positivo_retorna_zero():
    assert truncate_number(3.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_parte_decimal_pequena():
    assert truncate_number(0.25) == 0.25


def test_r1_numero_menor_que_um_retorna_ele_mesmo():
    assert truncate_number(0.75) == 0.75


def test_r1_inteiro_grande_retorna_zero():
    assert truncate_number(1234567.0) == 0.0


def test_r1_decimal_com_parte_inteira_grande():
    assert truncate_number(1000000.125) == 0.125


def test_r1_valor_pequeno_positivo_sem_parte_inteira():
    assert truncate_number(1e-9) == pytest.approx(1e-9)


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for n in [0.1, 2.9, 10.999, 42.5]:
        assert 0.0 <= truncate_number(n) < 1.0


# R1 — Comportamento com números negativos (comportamento atual de `%`).


def test_r1_negativo_com_parte_decimal_retorna_complemento_positivo():
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-3.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento():
    assert truncate_number(-0.25) == 0.75


def test_r1_negativo_menor_que_menos_um():
    assert truncate_number(-1.5) == 0.5


# R1 — Valores-limite da fronteira em torno de 1.0 (múltiplos de 1).


def test_r1_limite_logo_abaixo_de_um():
    assert truncate_number(0.9999999999) == pytest.approx(0.9999999999)


def test_r1_limite_exatamente_um_retorna_zero():
    assert truncate_number(1.0) == 0.0


def test_r1_limite_logo_acima_de_um():
    assert truncate_number(1.0000001) == pytest.approx(0.0000001)


def test_r1_limite_exatamente_dois_retorna_zero():
    assert truncate_number(2.0) == 0.0


# R1 — Valores especiais de ponto flutuante.


def test_r1_infinito_positivo_retorna_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_infinito_negativo_retorna_nan():
    assert math.isnan(truncate_number(float("-inf")))


def test_r1_nan_retorna_nan():
    assert math.isnan(truncate_number(float("nan")))


# Entradas inválidas (tipo não numérico): o comportamento atual é levantar TypeError.


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])


# Inteiros (int é aceito pelo operador % e retorna float).


def test_r1_inteiro_do_tipo_int_retorna_zero():
    result = truncate_number(7)
    assert result == 0
    assert isinstance(result, float)


def test_r1_inteiro_negativo_do_tipo_int():
    assert truncate_number(-7) == 0.0
