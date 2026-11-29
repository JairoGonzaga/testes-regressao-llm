import pytest

from alvo import prime_fib


# R1 — prime_fib(n) retorna o n-ésimo número que é, ao mesmo tempo,
# número de Fibonacci e número primo. Exemplos da docstring:
# prime_fib(1)=2, prime_fib(2)=3, prime_fib(3)=5, prime_fib(4)=13, prime_fib(5)=89.


def test_r1_primeiro_fibonacci_primo_e_2():
    assert prime_fib(1) == 2


def test_r1_segundo_fibonacci_primo_e_3():
    assert prime_fib(2) == 3


def test_r1_terceiro_fibonacci_primo_e_5():
    assert prime_fib(3) == 5


def test_r1_quarto_fibonacci_primo_e_13():
    assert prime_fib(4) == 13


def test_r1_quinto_fibonacci_primo_e_89():
    assert prime_fib(5) == 89


def test_r1_resultados_sao_estritamente_crescentes_nos_exemplos():
    valores = [prime_fib(i) for i in range(1, 6)]
    assert valores == sorted(valores)
    assert len(set(valores)) == len(valores)


def test_r1_resultados_da_docstring_em_sequencia():
    esperado = [2, 3, 5, 13, 89]
    assert [prime_fib(i) for i in range(1, 6)] == esperado
