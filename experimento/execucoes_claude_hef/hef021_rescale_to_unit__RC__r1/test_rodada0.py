import math

import pytest

from alvo import rescale_to_unit


# R1: Dada uma lista de números (com pelo menos dois elementos), aplica uma
# transformação linear tal que o menor número vira 0 e o maior vira 1.


def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_dois_elementos_minimo_e_maximo():
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]


def test_r1_dois_elementos_invertidos_mantem_ordem_da_entrada():
    # Menor vem depois do maior: a transformação preserva a posição original.
    assert rescale_to_unit([5.0, 1.0]) == [1.0, 0.0]


def test_r1_menor_vira_zero_e_maior_vira_um():
    result = rescale_to_unit([3.0, -2.0, 7.0, 0.5])
    assert result[1] == 0.0  # -2.0 é o mínimo
    assert result[2] == 1.0  # 7.0 é o máximo


def test_r1_ordem_original_preservada():
    assert rescale_to_unit([4.0, 1.0, 3.0, 2.0]) == [1.0, 0.0, 2.0 / 3.0, 1.0 / 3.0]


def test_r1_valores_negativos():
    assert rescale_to_unit([-10.0, -5.0, 0.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_mistos_negativos_e_positivos():
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_inteiros_sao_convertidos_para_float():
    result = rescale_to_unit([1, 2, 3])
    assert result == [0.0, 0.5, 1.0]
    assert all(isinstance(x, float) for x in result)


def test_r1_elementos_repetidos_no_meio():
    assert rescale_to_unit([1.0, 3.0, 3.0, 2.0, 1.0]) == [0.0, 1.0, 1.0, 0.5, 0.0]


def test_r1_minimo_e_maximo_repetidos():
    assert rescale_to_unit([2.0, 2.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_r1_valores_muito_grandes():
    assert rescale_to_unit([1e12, 2e12, 3e12]) == [0.0, 0.5, 1.0]


def test_r1_valores_muito_pequenos():
    result = rescale_to_unit([1e-12, 2e-12, 3e-12])
    assert math.isclose(result[0], 0.0, abs_tol=1e-12)
    assert math.isclose(result[1], 0.5)
    assert math.isclose(result[2], 1.0)


def test_r1_resultado_tem_mesmo_tamanho_da_entrada():
    numbers = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
    assert len(rescale_to_unit(numbers)) == len(numbers)


def test_r1_entrada_nao_e_modificada():
    numbers = [1.0, 2.0, 3.0]
    rescale_to_unit(numbers)
    assert numbers == [1.0, 2.0, 3.0]


def test_r1_retorna_nova_lista():
    numbers = [1.0, 2.0, 3.0]
    result = rescale_to_unit(numbers)
    assert result is not numbers


def test_r1_valores_fracionarios():
    assert rescale_to_unit([0.1, 0.2, 0.3]) == pytest.approx([0.0, 0.5, 1.0])


# R1 — entradas inválidas (regra exige pelo menos dois elementos)


def test_r1_lista_vazia_levanta_value_error():
    # min() em lista vazia levanta ValueError.
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_um_elemento_levanta_zero_division_error():
    # max == min, então a divisão por zero é levantada.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0])


def test_r1_todos_iguais_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0, 2.0])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(None)


def test_r1_entrada_com_nan_propaga_nan():
    result = rescale_to_unit([1.0, float("nan"), 3.0])
    assert math.isnan(result[1])
