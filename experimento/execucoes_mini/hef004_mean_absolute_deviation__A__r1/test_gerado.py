import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_mean|, em torno da média do conjunto

def test_r1_exemplo_da_docstring():
    # Regra R1: exemplo oficial da docstring
    # média = 2.5; desvios = 1.5, 0.5, 0.5, 1.5; média dos desvios = 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_r1_um_unico_elemento_resulta_em_zero():
    # Regra R1: com um só elemento, x == x_mean, logo MAD = 0
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_r1_valores_identicos_resultam_em_zero():
    # Regra R1: todos iguais => todos os desvios são zero
    assert mean_absolute_deviation([3.0, 3.0, 3.0, 3.0]) == pytest.approx(0.0)


def test_r1_valores_negativos():
    # Regra R1: média = -2.0; desvios = 1.0, 1.0, 1.0... -> [-1, -3, -2]
    # |x - média| = 1, 1, 0 -> média = 2/3
    assert mean_absolute_deviation([-1.0, -3.0, -2.0]) == pytest.approx(2.0 / 3.0)


def test_r1_mistura_de_positivos_e_negativos():
    # Regra R1: média = 0; desvios absolutos = 2, 1, 0, 1, 2 -> média = 1.2
    assert mean_absolute_deviation([-2.0, -1.0, 0.0, 1.0, 2.0]) == pytest.approx(1.2)


def test_r1_resultado_nao_depende_da_ordem():
    # Regra R1: a média dos desvios absolutos independe da ordem dos elementos
    a = mean_absolute_deviation([1.0, 5.0, 2.0, 8.0])
    b = mean_absolute_deviation([8.0, 2.0, 5.0, 1.0])
    assert a == pytest.approx(b)


def test_r1_valores_fracionarios():
    # Regra R1: média = 1.25; desvios = 0.75, 0.25, 0.25, 0.75 -> média = 0.5
    assert mean_absolute_deviation([0.5, 1.0, 1.0, 2.0]) == pytest.approx(0.5)


def test_r1_resultado_nunca_negativo():
    # Regra R1: média de valores absolutos é não negativa
    result = mean_absolute_deviation([10.0, -4.0, 7.5, 0.0, 3.3])
    assert result >= 0.0


def test_r1_escala_multiplicativa():
    # Regra R1: multiplicar todos os valores por k multiplica o MAD por |k|
    base = [1.0, 2.0, 3.0, 4.0]
    scaled = [2.0 * x for x in base]
    assert mean_absolute_deviation(scaled) == pytest.approx(
        2.0 * mean_absolute_deviation(base)
    )


def test_r1_translacao_nao_altera_resultado():
    # Regra R1: somar uma constante a todos os valores desloca a média
    # igualmente, sem alterar os desvios
    base = [1.0, 2.0, 3.0, 4.0]
    shifted = [x + 100.0 for x in base]
    assert mean_absolute_deviation(shifted) == pytest.approx(
        mean_absolute_deviation(base)
    )


def test_r1_retorna_tipo_numerico_float():
    # Regra R1: o resultado é um valor numérico (média de reais)
    result = mean_absolute_deviation([1.0, 2.0, 3.0])
    assert isinstance(result, float)
    assert not math.isnan(result)
