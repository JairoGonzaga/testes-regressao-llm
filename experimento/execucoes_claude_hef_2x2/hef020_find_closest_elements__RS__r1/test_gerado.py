import math

import pytest

from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 - Retorna o par de elementos mais próximos, em ordem (menor, maior).
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_par_com_decimal():
    # Exemplo da docstring: 2.0 e 2.2 são os mais próximos.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_exemplo_docstring_elementos_repetidos():
    # Exemplo da docstring: dois valores iguais a 2.0 -> distância 0.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_em_ordem_menor_maior_mesmo_com_entrada_invertida():
    # A entrada traz o maior primeiro; a saída deve estar ordenada.
    assert find_closest_elements([2.2, 1.0, 5.0, 2.0, 3.0, 4.0]) == (2.0, 2.2)


def test_r1_par_mais_proximo_nao_adjacente_na_lista():
    # Os mais próximos (10.0 e 10.1) estão nas extremidades da lista.
    assert find_closest_elements([10.0, 50.0, 100.0, 10.1]) == (10.0, 10.1)


def test_r1_par_no_inicio_da_lista():
    assert find_closest_elements([1.0, 1.1, 9.0, 20.0]) == (1.0, 1.1)


def test_r1_par_no_fim_da_lista():
    assert find_closest_elements([1.0, 9.0, 20.0, 20.5]) == (20.0, 20.5)


def test_r1_retorna_tupla():
    resultado = find_closest_elements([1.0, 2.0, 3.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_inteiros_como_entrada():
    assert find_closest_elements([1, 5, 9, 4]) == (4, 5)


def test_r1_numeros_negativos():
    assert find_closest_elements([-10.0, -3.0, -2.5, 7.0]) == (-3.0, -2.5)


def test_r1_mistura_negativos_e_positivos_cruzando_zero():
    # -0.1 e 0.1 estão mais próximos (distância 0.2) que -0.1 e 0.5.
    assert find_closest_elements([-0.1, 0.5, 0.1, 3.0]) == (-0.1, 0.1)


def test_r1_numeros_muito_grandes():
    assert find_closest_elements([1e12, 1e12 + 1.0, 5e12]) == (1e12, 1e12 + 1.0)


def test_r1_numeros_muito_pequenos():
    assert find_closest_elements([1e-9, 3e-9, 1e-8]) == (1e-9, 3e-9)


# ---------------------------------------------------------------------------
# Valores-limite: lista mínima (dois elementos) e empates.
# ---------------------------------------------------------------------------

def test_r1_limite_minimo_dois_elementos():
    # Com exatamente dois elementos, o único par possível é retornado.
    assert find_closest_elements([3.0, 1.0]) == (1.0, 3.0)


def test_r1_limite_dois_elementos_iguais():
    assert find_closest_elements([4.0, 4.0]) == (4.0, 4.0)


def test_r1_limite_dois_elementos_ordenados():
    assert find_closest_elements([1.0, 2.0]) == (1.0, 2.0)


def test_r1_empate_retorna_primeiro_par_encontrado_na_varredura():
    # Duas distâncias iguais (1.0): o código mantém o primeiro encontrado
    # (comparação estrita "<"), que é o par (1.0, 2.0).
    assert find_closest_elements([1.0, 2.0, 3.0]) == (1.0, 2.0)


def test_r1_empate_distancia_igual_em_outro_trecho():
    # Pares (1,2) e (5,6) têm distância 1; o primeiro vence.
    assert find_closest_elements([1.0, 2.0, 5.0, 6.0]) == (1.0, 2.0)


def test_r1_distancia_zero_com_elementos_repetidos_no_meio():
    assert find_closest_elements([9.0, 2.0, 7.0, 2.0, 0.5]) == (2.0, 2.0)


def test_r1_limite_distancia_exatamente_igual_nao_substitui():
    # Após encontrar distância 0.5 em (1.0, 1.5), o par (3.0, 3.5),
    # também com distância 0.5, não substitui o anterior.
    assert find_closest_elements([1.0, 1.5, 3.0, 3.5]) == (1.0, 1.5)


def test_r1_limite_distancia_estritamente_menor_substitui():
    # (3.0, 3.4) tem distância 0.4 < 0.5, portanto substitui.
    assert find_closest_elements([1.0, 1.5, 3.0, 3.4]) == (3.0, 3.4)


def test_r1_ponto_flutuante_proximos_mas_nao_iguais():
    assert find_closest_elements([0.1, 0.2, 0.30000001]) == (0.2, 0.30000001)


# ---------------------------------------------------------------------------
# Entradas inválidas / fora da especificação.
# A especificação exige lista de comprimento >= 2. O código atual, com
# lista de tamanho < 2, retorna None (closest_pair nunca é definido).
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_none():
    assert find_closest_elements([]) is None


def test_r1_um_elemento_retorna_none():
    assert find_closest_elements([5.0]) is None


def test_r1_entrada_com_nan_retorna_par_com_nan():
    # NaN não é comparável: abs(nan - x) < distance é sempre falso após a
    # primeira distância. O código atual retorna o primeiro par formado.
    resultado = find_closest_elements([float("nan"), 1.0, 2.0])
    assert resultado is not None
    assert len(resultado) == 2
    assert math.isnan(resultado[0]) or math.isnan(resultado[1])
