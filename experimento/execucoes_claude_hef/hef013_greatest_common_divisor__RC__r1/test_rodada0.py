"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual (correto e em produção) do algoritmo de
Euclides iterativo. Qualquer mudança que altere esses resultados deve
fazer o teste falhar.
"""
import pytest

from alvo import greatest_common_divisor


# R1 — Exemplos da docstring original do HumanEval

def test_r1_exemplo_docstring_3_5_resulta_1():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_25_15_resulta_5():
    assert greatest_common_divisor(25, 15) == 5


# R1 — Caminho do laço: b != 0 executa ao menos uma iteração

def test_r1_laço_executa_uma_iteracao_quando_b_nao_zero():
    # a=10, b=4 -> (4, 2) -> (2, 0) -> retorna 2
    assert greatest_common_divisor(10, 4) == 2


def test_r1_laço_executa_multiplas_iteracoes():
    # 48, 18 -> (18,12) -> (12,6) -> (6,0) -> 6
    assert greatest_common_divisor(48, 18) == 6


# R1 — Caminho de saída imediata: b == 0 (laço não executa)

def test_r1_b_zero_retorna_a_sem_iterar():
    assert greatest_common_divisor(7, 0) == 7


def test_r1_b_zero_com_a_zero_retorna_zero():
    assert greatest_common_divisor(0, 0) == 0


# R1 — Caso a == 0 com b != 0: primeira iteração troca os valores

def test_r1_a_zero_b_positivo_retorna_b():
    assert greatest_common_divisor(0, 9) == 9


# R1 — Divisibilidade e casos em que um divide o outro

def test_r1_a_multiplo_de_b_retorna_b():
    assert greatest_common_divisor(15, 5) == 5


def test_r1_b_multiplo_de_a_retorna_a():
    assert greatest_common_divisor(5, 15) == 5


def test_r1_a_igual_b_retorna_o_proprio_valor():
    assert greatest_common_divisor(12, 12) == 12


def test_r1_coprimos_retornam_1():
    assert greatest_common_divisor(35, 64) == 1


def test_r1_1_com_qualquer_valor_retorna_1():
    assert greatest_common_divisor(1, 997) == 1
    assert greatest_common_divisor(997, 1) == 1


# R1 — Valores-limite de magnitude e sinal (comportamento atual de a % b)

def test_r1_a_maior_que_b_e_b_maior_que_a_sao_simetricos():
    assert greatest_common_divisor(54, 24) == greatest_common_divisor(24, 54) == 6


def test_r1_valores_grandes():
    assert greatest_common_divisor(2**31 - 1, 2**16 + 1) == 1
    assert greatest_common_divisor(10**18, 10**12) == 10**12


def test_r1_potencias_de_dois():
    assert greatest_common_divisor(2**20, 2**12) == 2**12




def test_r1_resultado_pode_ser_negativo_quando_a_negativo_e_b_zero():
    # Com b == 0 o código devolve a sem normalizar o sinal.
    assert greatest_common_divisor(-8, 0) == -8


# R1 — Entradas inválidas: o código não valida tipos

def test_r1_float_nao_e_validado_e_retorna_float():
    # Comportamento atual: aceita floats sem erro.
    resultado = greatest_common_divisor(12.0, 8.0)
    assert resultado == 4.0


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 5)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)
