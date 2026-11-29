import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_média| em torno da média do conjunto.

def test_r1_exemplo_da_docstring():
    # Caso documentado: média = 2.5, desvios = [1.5, 0.5, 0.5, 1.5], MAD = 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_r1_elemento_unico_resulta_em_zero():
    # Um único valor coincide com a média: desvio zero.
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_r1_valores_iguais_resultam_em_zero():
    # Todos os valores iguais => todos coincidem com a média => MAD = 0.
    assert mean_absolute_deviation([3.0, 3.0, 3.0]) == pytest.approx(0.0)


def test_r1_usa_valor_absoluto_das_diferencas():
    # Média = 0; desvios absolutos = [2, 2]; MAD = 2.
    # Se o valor absoluto fosse ignorado, o resultado seria 0.
    assert mean_absolute_deviation([-2.0, 2.0]) == pytest.approx(2.0)


def test_r1_media_dos_desvios_absolutos_com_n_impar():
    # Média = 3.0; desvios absolutos = [2, 1, 0, 1, 2]; soma = 6; MAD = 6/5 = 1.2
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)


def test_r1_valores_negativos():
    # Média = -2.0; desvios absolutos = [1, 1, 1] ... ajustado: [-3, -2, -1]
    # média = -2.0; desvios = [1.0, 0.0, 1.0]; MAD = 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_r1_resultado_nao_negativo():
    # MAD é média de valores absolutos, portanto nunca é negativo.
    resultado = mean_absolute_deviation([-10.0, 0.5, 7.25, 100.0])
    assert resultado >= 0.0


def test_r1_escala_proporcional():
    # Multiplicar todos os valores por k multiplica o MAD por |k|.
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    escalado = mean_absolute_deviation([2.0, 4.0, 6.0, 8.0])
    assert escalado == pytest.approx(2.0 * base)


def test_r1_invariante_a_translacao():
    # Somar uma constante a todos os valores não altera as diferenças para a média.
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    deslocado = mean_absolute_deviation([101.0, 102.0, 103.0, 104.0])
    assert deslocado == pytest.approx(base)


def test_r1_retorna_numero_real():
    resultado = mean_absolute_deviation([1.0, 2.0, 4.0])
    assert isinstance(resultado, float)
    assert not math.isnan(resultado)
