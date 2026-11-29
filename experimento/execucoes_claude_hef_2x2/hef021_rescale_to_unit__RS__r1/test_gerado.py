import math

import pytest

from alvo import rescale_to_unit


# R1 — Reescala linear: menor valor -> 0, maior valor -> 1.

def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_dois_elementos_minimo_valido():
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]


def test_r1_dois_elementos_invertidos():
    assert rescale_to_unit([1.0, 0.0]) == [1.0, 0.0]


def test_r1_menor_vira_zero_e_maior_vira_um():
    result = rescale_to_unit([3.0, -2.0, 7.0, 1.5])
    assert result[1] == 0.0  # menor valor (-2.0)
    assert result[2] == 1.0  # maior valor (7.0)


def test_r1_transformacao_linear_preserva_proporcoes():
    result = rescale_to_unit([10.0, 20.0, 30.0, 40.0])
    assert result == [0.0, pytest.approx(1 / 3), pytest.approx(2 / 3), 1.0]


def test_r1_valores_negativos():
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_mistos_positivos_e_negativos():
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_r1_ordem_original_e_preservada():
    result = rescale_to_unit([5.0, 1.0, 3.0])
    assert result == [1.0, 0.0, 0.5]


def test_r1_valores_repetidos_no_minimo_e_maximo():
    assert rescale_to_unit([2.0, 2.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_r1_valores_iguais_nao_negativos_zero_divisao():
    # Caminho com max == min: a divisão por zero é o comportamento atual.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([4.0, 4.0, 4.0])


def test_r1_lista_com_um_elemento_levanta_zero_divisao():
    # Entrada inválida pela regra (mínimo de dois elementos): max == min -> divisão por zero.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([7.0])


def test_r1_lista_vazia_levanta_value_error():
    # min() de lista vazia levanta ValueError antes de qualquer divisão.
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_inteiros_retornam_floats():
    result = rescale_to_unit([1, 2, 3])
    assert result == [0.0, 0.5, 1.0]
    assert all(isinstance(x, float) for x in result)


def test_r1_resultado_e_nova_lista_nao_altera_entrada():
    entrada = [1.0, 2.0, 3.0]
    original = list(entrada)
    result = rescale_to_unit(entrada)
    assert entrada == original
    assert result is not entrada


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
    assert len(rescale_to_unit(entrada)) == len(entrada)


def test_r1_valores_muito_pequenos_diferenca_pequena():
    result = rescale_to_unit([1e-9, 2e-9, 3e-9])
    assert result[0] == 0.0
    assert result[2] == 1.0
    assert result[1] == pytest.approx(0.5)


def test_r1_valores_grandes():
    result = rescale_to_unit([1e12, 2e12, 3e12])
    assert result == [0.0, 0.5, 1.0]


def test_r1_elementos_intermediarios_entre_zero_e_um():
    result = rescale_to_unit([0.0, 0.3, 0.7, 1.0])
    assert all(0.0 <= x <= 1.0 for x in result)
    assert result[0] == 0.0
    assert result[-1] == 1.0


def test_r1_valor_nan_propaga_resultado_nan():
    # NaN em lista: min/max usam comparação; o resultado contém NaN.
    result = rescale_to_unit([1.0, math.nan, 3.0])
    assert any(math.isnan(x) for x in result)
