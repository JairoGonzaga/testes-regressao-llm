import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - média(x)| em torno da média do conjunto


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_lista_com_um_elemento_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elementos_iguais_retorna_zero():
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == 0.0


def test_r1_dois_elementos():
    # média = 2.0, desvios = 1.0 e 1.0 -> MAD = 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_valores_negativos():
    # média = -2.0, desvios absolutos = 1.0, 0.0, 1.0 -> MAD = 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_r1_mistura_de_positivos_e_negativos():
    # média = 0.0, desvios absolutos = 1, 1, 2, 2 -> MAD = 1.5
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5


def test_r1_resultado_sempre_nao_negativo():
    assert mean_absolute_deviation([-10.0, 0.0, 10.0]) >= 0.0


def test_r1_valores_decimais():
    assert mean_absolute_deviation([0.5, 1.5, 2.5]) == pytest.approx(2.0 / 3.0)


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e6, 2e6, 3e6]) == pytest.approx(2e6 / 3.0)


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-9, 2e-9, 3e-9]) == pytest.approx(2e-9 / 3.0)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    a = mean_absolute_deviation([1.0, 2.0, 3.0, 10.0])
    b = mean_absolute_deviation([10.0, 3.0, 1.0, 2.0])
    assert a == pytest.approx(b)


def test_r1_inteiros_sao_aceitos_e_retornam_float():
    resultado = mean_absolute_deviation([1, 2, 3, 4])
    assert isinstance(resultado, float)
    assert resultado == 1.0


def test_r1_lista_com_nan_propaga_nan():
    resultado = mean_absolute_deviation([1.0, float("nan"), 3.0])
    assert math.isnan(resultado)


def test_r1_lista_com_infinito_retorna_nan():
    # inf - inf -> nan na média; o código atual retorna nan
    resultado = mean_absolute_deviation([1.0, float("inf")])
    assert math.isnan(resultado)


# Entradas inválidas: o código atual não valida entrada


def test_r1_lista_vazia_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])
