import math

import pytest

from alvo import mean_absolute_deviation


# R1 - Caminho principal: MAD = média de |x - média(x)|

def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_elemento_unico_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_todos_elementos_iguais_retorna_zero():
    assert mean_absolute_deviation([7.0, 7.0, 7.0, 7.0]) == 0.0


def test_r1_dois_elementos_simetricos():
    assert mean_absolute_deviation([0.0, 10.0]) == 5.0


def test_r1_valores_negativos():
    assert mean_absolute_deviation([-3.0, -1.0, 1.0, 3.0]) == 2.0


def test_r1_mistura_negativos_e_positivos():
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == pytest.approx(4.0 / 3.0)


def test_r1_valores_nao_inteiros():
    assert mean_absolute_deviation([0.5, 1.5, 2.5]) == pytest.approx(2.0 / 3.0)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    a = mean_absolute_deviation([1.0, 2.0, 3.0, 10.0])
    b = mean_absolute_deviation([10.0, 3.0, 1.0, 2.0])
    assert a == b


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e9, 2e9, 3e9, 4e9]) == 1e9


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-9, 3e-9]) == pytest.approx(1e-9)


def test_r1_resultado_e_float():
    assert isinstance(mean_absolute_deviation([1.0, 2.0]), float)


def test_r1_inteiros_sao_aceitos_e_retornam_float():
    resultado = mean_absolute_deviation([1, 2, 3, 4])
    assert resultado == 1.0
    assert isinstance(resultado, float)


def test_r1_resultado_nunca_negativo():
    assert mean_absolute_deviation([-5.0, 12.0, 3.0, -8.0]) >= 0.0


def test_r1_nan_propaga_para_resultado():
    resultado = mean_absolute_deviation([1.0, float("nan"), 3.0])
    assert math.isnan(resultado)


def test_r1_infinito_propaga_para_resultado():
    resultado = mean_absolute_deviation([1.0, float("inf")])
    assert math.isinf(resultado) or math.isnan(resultado)


# Entradas inválidas: o código atual não trata explicitamente, então
# o comportamento fixado é a exceção que a aritmética Python levanta.

def test_r1_lista_vazia_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(5.0)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "dois", 3.0])
