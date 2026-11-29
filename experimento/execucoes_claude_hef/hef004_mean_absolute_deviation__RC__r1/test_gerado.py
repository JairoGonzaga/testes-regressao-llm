import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - média(x)|


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_lista_com_um_elemento_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elementos_iguais_retorna_zero():
    assert mean_absolute_deviation([7.0, 7.0, 7.0, 7.0]) == 0.0


def test_r1_dois_elementos_simetricos_em_torno_da_media():
    # média = 2.0; desvios absolutos = 1.0 e 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_valores_negativos():
    # média = -2.0; desvios absolutos = 1.0, 0.0, 1.0
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_r1_mistura_de_negativos_e_positivos():
    # média = 0.0; desvios absolutos = 2.0, 1.0, 1.0, 2.0
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5


def test_r1_valores_fracionarios():
    # média = 0.25; desvios = 0.25, 0.25, 0.75, 0.25 -> soma 1.5 / 4
    assert mean_absolute_deviation([0.0, 0.0, 1.0, 0.0]) == pytest.approx(0.375)


def test_r1_inteiros_sao_aceitos():
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0


def test_r1_resultado_e_float():
    resultado = mean_absolute_deviation([1, 2, 3, 4])
    assert isinstance(resultado, float)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == mean_absolute_deviation(
        [1.0, 2.0, 3.0, 4.0]
    )


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e6, 2e6, 3e6, 4e6]) == pytest.approx(1e6)


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-9, 2e-9, 3e-9, 4e-9]) == pytest.approx(1e-9)


def test_r1_lista_vazia_levanta_zero_division_error():
    # Comportamento atual: divisão por len(numbers) == 0
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])


def test_r1_nan_propaga_para_resultado():
    assert math.isnan(mean_absolute_deviation([1.0, float("nan"), 3.0]))


def test_r1_infinito_propaga_para_resultado():
    assert math.isnan(mean_absolute_deviation([1.0, float("inf")]))
