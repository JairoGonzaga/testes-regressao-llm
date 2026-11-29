"""Testes de regressão para fib (HumanEval/55 / HumanEvalFix Python/55).

Fixam o comportamento atual da implementação recursiva:
- fib(0) == 0
- fib(1) == 1
- fib(n) == fib(n-1) + fib(n-2) para n >= 2
"""

import pytest

from alvo import fib


# R1 — Exemplos da docstring


def test_r1_docstring_exemplo_fib_10_retorna_55():
    assert fib(10) == 55


def test_r1_docstring_exemplo_fib_1_retorna_1():
    assert fib(1) == 1


def test_r1_docstring_exemplo_fib_8_retorna_21():
    assert fib(8) == 21


# R1 — Caminho if n == 0 (valor-limite inferior)


def test_r1_caminho_n_igual_a_0_retorna_0():
    assert fib(0) == 0


def test_r1_limite_n_0_retorno_inteiro_zero_exato():
    resultado = fib(0)
    assert resultado == 0
    assert type(resultado) is int


# R1 — Caminho if n == 1 (fronteira entre os casos base)


def test_r1_caminho_n_igual_a_1_retorna_1():
    assert fib(1) == 1


def test_r1_limite_n_1_retorno_inteiro_um_exato():
    resultado = fib(1)
    assert resultado == 1
    assert type(resultado) is int


# R1 — Caminho recursivo (n >= 2): valores-limite logo acima dos casos base


def test_r1_recursivo_n_igual_a_2_retorna_1():
    assert fib(2) == 1


def test_r1_recursivo_n_igual_a_3_retorna_2():
    assert fib(3) == 2


def test_r1_recursivo_n_igual_a_4_retorna_3():
    assert fib(4) == 3


def test_r1_recursivo_n_igual_a_5_retorna_5():
    assert fib(5) == 5


def test_r1_recursivo_n_igual_a_6_retorna_8():
    assert fib(6) == 8


def test_r1_recursivo_n_igual_a_7_retorna_13():
    assert fib(7) == 13


def test_r1_recursivo_n_igual_a_9_retorna_34():
    assert fib(9) == 34


def test_r1_recursivo_n_igual_a_11_retorna_89():
    assert fib(11) == 89


def test_r1_recursivo_n_igual_a_12_retorna_144():
    assert fib(12) == 144


def test_r1_recursivo_n_igual_a_15_retorna_610():
    assert fib(15) == 610


def test_r1_recursivo_n_igual_a_20_retorna_6765():
    assert fib(20) == 6765


# R1 — Relação de recorrência fib(n) = fib(n-1) + fib(n-2) para n >= 2


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8, 9, 10, 15])
def test_r1_recorrencia_fib_n_igual_soma_dos_dois_anteriores(n):
    assert fib(n) == fib(n - 1) + fib(n - 2)


# R1 — Sequência completa dos primeiros termos


def test_r1_sequencia_inicial_completa_0_a_10():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib(i) for i in range(11)] == esperado


# R1 — Entradas inválidas / fora do domínio (comportamento atual do código)
# Para n < 0 não há caso base: a recursão não termina e estoura a pilha.


def test_r1_entrada_negativa_n_menos_1_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-1)


def test_r1_entrada_negativa_n_menos_2_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-2)


# R1 — Tipos não inteiros: comparações com 0 e 1 e subtração funcionam para
# bool/float, então o código aceita esses valores sem validação explícita.


def test_r1_entrada_bool_true_equivale_a_1():
    assert fib(True) == 1


def test_r1_entrada_bool_false_equivale_a_0():
    assert fib(False) == 0


def test_r1_entrada_float_1_0_equivale_a_1():
    assert fib(1.0) == 1


def test_r1_entrada_float_0_0_equivale_a_0():
    assert fib(0.0) == 0
