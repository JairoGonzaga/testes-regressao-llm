"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual (correto e em produção) do cálculo do MDC
pelo algoritmo de Euclides iterativo.
"""

import pytest

from alvo import greatest_common_divisor


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_primos_entre_si():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_multiplos():
    assert greatest_common_divisor(25, 15) == 5


# R1 — Caminho do laço: b == 0 desde o início (laço não executa)


def test_r1_b_zero_retorna_a():
    assert greatest_common_divisor(7, 0) == 7


def test_r1_b_zero_com_a_zero():
    assert greatest_common_divisor(0, 0) == 0


def test_r1_b_zero_com_a_negativo():
    assert greatest_common_divisor(-12, 0) == -12


# R1 — Caminho do laço: a == 0 (primeira iteração troca os valores)


def test_r1_a_zero_retorna_b():
    assert greatest_common_divisor(0, 9) == 9


def test_r1_a_zero_b_negativo():
    assert greatest_common_divisor(0, -9) == -9


# R1 — Um único passo do laço


def test_r1_um_passo_de_euclides():
    # 10 % 5 == 0 -> a=5, b=0 -> retorna 5
    assert greatest_common_divisor(10, 5) == 5


def test_r1_a_menor_que_b_uma_troca():
    # a=3, b=12 -> a=12, b=3 -> a=3, b=0 -> retorna 3
    assert greatest_common_divisor(3, 12) == 3


# R1 — Múltiplas iterações do laço


def test_r1_multiplas_iteracoes_fibonacci():
    # 89 e 55 são consecutivos de Fibonacci: MDC = 1
    assert greatest_common_divisor(89, 55) == 1


def test_r1_multiplas_iteracoes_com_fator_comum():
    # 48 e 18 -> 18 e 12 -> 12 e 6 -> 6 e 0 -> 6
    assert greatest_common_divisor(48, 18) == 6


def test_r1_ordem_invertida_mesmo_resultado():
    assert greatest_common_divisor(18, 48) == 6


# R1 — Valores iguais


def test_r1_iguais_positivos():
    assert greatest_common_divisor(42, 42) == 42


def test_r1_iguais_um():
    assert greatest_common_divisor(1, 1) == 1


def test_r1_iguais_negativos():
    assert greatest_common_divisor(-8, -8) == -8


# R1 — Valores-limite: 1 e primos


def test_r1_um_com_valor_grande():
    assert greatest_common_divisor(1, 1_000_000) == 1


def test_r1_primo_com_composto_nao_divisivel():
    assert greatest_common_divisor(13, 100) == 1


def test_r1_primo_divide_composto():
    assert greatest_common_divisor(13, 169) == 13


# R1 — Potências de dois (limite do laço com % sem resto)


def test_r1_potencias_de_dois():
    assert greatest_common_divisor(1024, 64) == 64


# R1 — Sinais: o código não normaliza sinal, o resultado segue o algoritmo


def test_r1_a_negativo_b_positivo():
    # -12 % 8 == 4 em Python -> (8, 4) -> (4, 0) -> 4
    assert greatest_common_divisor(-12, 8) == 4


def test_r1_a_positivo_b_negativo():
    # 12 % -8 == -4 em Python -> (-8, -4) -> (-4, 0) -> -4
    assert greatest_common_divisor(12, -8) == -4


def test_r1_ambos_negativos():
    # -48 % -18 == -12 -> (-18, -12) -> (-12, -6) -> (-6, 0) -> -6
    assert greatest_common_divisor(-48, -18) == -6


# R1 — Entradas grandes


def test_r1_valores_grandes():
    assert greatest_common_divisor(10**18, 10**12) == 10**12


# R1 — Entradas inválidas: o código não valida tipos.
# Com float, a condição `while b` e o operador % funcionam e o resultado é float.


def test_r1_float_inteiro_equivalente_retorna_float():
    result = greatest_common_divisor(12.0, 8.0)
    assert result == 4.0
    assert isinstance(result, float)


def test_r1_float_nao_inteiro_segue_algoritmo():
    # 5.5 % 2.0 == 1.5 -> (2.0, 1.5) -> (1.5, 0.5) -> (0.5, 0.0) -> 0.5
    assert greatest_common_divisor(5.5, 2.0) == 0.5


# R1 — Entradas inválidas: divisão por zero interna não ocorre quando b==0,
# mas com b não numérico a operação falha com TypeError.


def test_r1_b_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(10, None)


def test_r1_a_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 10)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)
