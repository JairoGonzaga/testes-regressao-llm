import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - média(x)|


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_lista_com_um_elemento_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elementos_iguais_retornam_zero():
    assert mean_absolute_deviation([2.0, 2.0, 2.0, 2.0]) == 0.0


def test_r1_dois_elementos_simetricos():
    # média = 2.0; desvios absolutos = [1.0, 1.0]
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_resultado_sempre_nao_negativo():
    assert mean_absolute_deviation([-3.0, 7.0, 0.5]) >= 0.0


def test_r1_valores_negativos():
    # média = -2.0; desvios absolutos = [1.0, 1.0, 0.0]... ajustado abaixo
    # numbers = [-3.0, -1.0] -> média -2.0 -> desvios [1.0, 1.0] -> MAD 1.0
    assert mean_absolute_deviation([-3.0, -1.0]) == 1.0


def test_r1_mistura_positivos_e_negativos():
    # média = 0.0; desvios absolutos = [2.0, 1.0, 1.0, 2.0] -> MAD 1.5
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5


def test_r1_valores_decimais():
    # média = 0.25; desvios = [0.25, 0.25, 0.75, 0.25] -> soma 1.5 -> MAD 0.375
    assert mean_absolute_deviation([0.0, 0.0, 1.0, 0.0]) == pytest.approx(0.375)


def test_r1_inteiros_sao_aceitos():
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0


def test_r1_resultado_e_float():
    resultado = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert isinstance(resultado, float)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == mean_absolute_deviation(
        [1.0, 2.0, 3.0, 4.0]
    )


def test_r1_escala_multiplicativa():
    # MAD escala linearmente com multiplicação por constante positiva
    assert mean_absolute_deviation([2.0, 4.0, 6.0, 8.0]) == pytest.approx(2.0)


def test_r1_translacao_nao_altera_resultado():
    assert mean_absolute_deviation([101.0, 102.0, 103.0, 104.0]) == pytest.approx(1.0)


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e6, 2e6, 3e6, 4e6]) == pytest.approx(1e6)


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-6, 2e-6, 3e-6, 4e-6]) == pytest.approx(1e-6)


# Entradas inválidas (comportamento atual: propagação de exceções nativas)


def test_r1_lista_vazia_levanta_zero_division_error():
    # len(numbers) == 0 -> divisão por zero no cálculo da média
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, None, 3.0])


def test_r1_elemento_string_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])


def test_r1_nan_propaga_para_resultado():
    resultado = mean_absolute_deviation([1.0, float("nan"), 3.0])
    assert math.isnan(resultado)


def test_r1_infinito_propaga_para_resultado():
    resultado = mean_absolute_deviation([1.0, float("inf"), 3.0])
    assert math.isnan(resultado) or math.isinf(resultado)
