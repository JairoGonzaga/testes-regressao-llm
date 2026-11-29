import math

import pytest

from alvo import rescale_to_unit


# R1 — Dada uma lista de números (com pelo menos dois elementos), aplicar uma
# transformação linear tal que o menor número vire 0 e o maior vire 1.


def test_r1_exemplo_da_docstring():
    # R1: exemplo oficial da especificação
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(
        [0.0, 0.25, 0.5, 0.75, 1.0]
    )


def test_r1_menor_vira_zero_e_maior_vira_um():
    # R1: o menor elemento deve tornar-se 0 e o maior, 1
    result = rescale_to_unit([3.0, 7.0, 11.0, 5.0])
    assert min(result) == pytest.approx(0.0)
    assert max(result) == pytest.approx(1.0)


def test_r1_dois_elementos_minimo_valido():
    # R1: caso-limite de dois elementos (menor = 0, maior = 1)
    assert rescale_to_unit([2.0, 10.0]) == pytest.approx([0.0, 1.0])


def test_r1_dois_elementos_ordem_invertida():
    # R1: a ordem de entrada não altera a regra de mínimo->0 e máximo->1
    assert rescale_to_unit([10.0, 2.0]) == pytest.approx([1.0, 0.0])


def test_r1_preserva_tamanho_da_lista():
    # R1: a transformação linear mapeia cada elemento; o tamanho é mantido
    numbers = [1.0, 4.0, 9.0, 16.0, 25.0]
    assert len(rescale_to_unit(numbers)) == len(numbers)


def test_r1_preserva_ordem_relativa():
    # R1: transformação linear crescente preserva a ordem dos elementos
    numbers = [5.0, 1.0, 3.0, 2.0, 4.0]
    result = rescale_to_unit(numbers)
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if numbers[i] < numbers[j]:
                assert result[i] < result[j]


def test_r1_transformacao_e_linear_afim():
    # R1: a transformação é linear (afim): diferenças proporcionais são preservadas
    numbers = [2.0, 6.0, 4.0, 10.0]
    result = rescale_to_unit(numbers)
    span = max(numbers) - min(numbers)
    for x, y in zip(numbers, result):
        assert y == pytest.approx((x - min(numbers)) / span)


def test_r1_valores_negativos():
    # R1: a regra vale também para números negativos
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == pytest.approx([0.0, 0.5, 1.0])


def test_r1_mistura_negativos_e_positivos():
    # R1: mínimo negativo deve virar 0 e máximo positivo deve virar 1
    result = rescale_to_unit([-10.0, 0.0, 10.0])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_r1_elementos_repetidos_nos_extremos():
    # R1: valores repetidos no mínimo e no máximo continuam mapeados a 0 e 1
    result = rescale_to_unit([1.0, 1.0, 5.0, 5.0])
    assert result == pytest.approx([0.0, 0.0, 1.0, 1.0])


def test_r1_saida_sempre_dentro_do_intervalo_unitario():
    # R1: como min->0 e max->1, todos os valores ficam em [0, 1]
    result = rescale_to_unit([-7.5, 2.25, 13.0, 0.0, 4.4])
    assert all(0.0 - 1e-12 <= v <= 1.0 + 1e-12 for v in result)


def test_r1_retorna_lista_de_floats():
    # R1: a saída é uma lista de números reais
    result = rescale_to_unit([1, 2, 3])
    assert isinstance(result, list)
    assert all(isinstance(v, float) for v in result)


def test_r1_entradas_inteiras_produzem_mesmo_resultado():
    # R1: entradas inteiras e de ponto flutuante equivalentes geram o mesmo resultado
    assert rescale_to_unit([1, 2, 3, 4, 5]) == pytest.approx(
        rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    )


def test_r1_invariante_a_escala_e_deslocamento():
    # R1: a transformação linear independe de deslocamento e escala aplicados à entrada
    base = [1.0, 3.0, 2.0, 8.0]
    shifted = [x * 10.0 + 100.0 for x in base]
    assert rescale_to_unit(base) == pytest.approx(rescale_to_unit(shifted))
