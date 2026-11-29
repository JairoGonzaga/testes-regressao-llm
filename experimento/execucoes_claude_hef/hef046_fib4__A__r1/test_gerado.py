import pytest
from alvo import fib4


# R1 - Casos base definidos na especificação
def test_r1_caso_base_n0():
    assert fib4(0) == 0


def test_r1_caso_base_n1():
    assert fib4(1) == 0


def test_r1_caso_base_n2():
    assert fib4(2) == 2


def test_r1_caso_base_n3():
    assert fib4(3) == 0


# R1 - Exemplos da docstring
def test_r1_exemplo_docstring_n5():
    assert fib4(5) == 4


def test_r1_exemplo_docstring_n6():
    assert fib4(6) == 8


def test_r1_exemplo_docstring_n7():
    assert fib4(7) == 14


# R1 - Recorrência fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4)
def test_r1_recorrencia_n4():
    # fib4(4) = fib4(3) + fib4(2) + fib4(1) + fib4(0) = 0 + 2 + 0 + 0 = 2
    assert fib4(4) == 2


def test_r1_recorrencia_valores_sequencia():
    # Sequência completa calculada pela recorrência a partir dos casos base
    esperado = [0, 0, 2, 0, 2, 4, 8, 14, 28, 52, 96]
    for n, valor in enumerate(esperado):
        assert fib4(n) == valor, f"falha em n={n}"


def test_r1_recorrencia_consistente_para_n_maior_que_4():
    # Verifica explicitamente a relação de recorrência para n >= 4
    for n in range(4, 20):
        assert fib4(n) == fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4), f"falha em n={n}"


# R1 - Entradas inválidas: a especificação não define o comportamento para
# valores negativos, portanto nenhum teste de exceção é incluído.
