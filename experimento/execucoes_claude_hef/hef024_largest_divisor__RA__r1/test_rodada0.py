import pytest

from alvo import largest_divisor


# R1 — Para um n dado, retorna o maior divisor de n estritamente menor que n.


def test_r1_docstring_example_15_returns_5():
    assert largest_divisor(15) == 5


def test_r1_result_is_strictly_less_than_n():
    assert largest_divisor(15) < 15


def test_r1_result_divides_n_evenly():
    assert 15 % largest_divisor(15) == 0


def test_r1_prime_number_returns_1():
    # Para primos, o único divisor próprio é 1.
    assert largest_divisor(7) == 1
    assert largest_divisor(13) == 1


def test_r1_even_number_returns_half():
    assert largest_divisor(10) == 5
    assert largest_divisor(100) == 50


def test_r1_square_number():
    assert largest_divisor(9) == 3
    assert largest_divisor(16) == 8


def test_r1_power_of_two():
    assert largest_divisor(2) == 1
    assert largest_divisor(4) == 2
    assert largest_divisor(8) == 4
    assert largest_divisor(1024) == 512


def test_r1_composite_with_multiple_divisors():
    # 12 = 2*2*3 -> divisores próprios: 1,2,3,4,6 -> maior é 6
    assert largest_divisor(12) == 6
    # 18 -> maior divisor próprio é 9
    assert largest_divisor(18) == 9


def test_r1_larger_numbers():
    assert largest_divisor(1000) == 500
    assert largest_divisor(999) == 333


def test_r1_returns_int_type():
    assert isinstance(largest_divisor(15), int)


# Valores-limite: menor entrada válida (n = 2 é o menor n com divisor próprio > 0)
def test_r1_boundary_smallest_input_2():
    assert largest_divisor(2) == 1


# Valores-limite do laço: range(n) começa em n-1; o primeiro i testado é n-1.
def test_r1_boundary_loop_starts_at_n_minus_1():
    # Para n = 3, o laço testa i = 2 (3 % 2 != 0), depois i = 1 (3 % 1 == 0).
    assert largest_divisor(3) == 1


# Limite do comparador `n % i == 0`: divisor exato versus resto não nulo.
def test_r1_boundary_remainder_nonzero_skipped():
    # 14 % 13 != 0, 14 % 8 != 0, 14 % 7 == 0 -> retorna 7
    assert largest_divisor(14) == 7


def test_r1_boundary_exact_divisor_detected():
    assert largest_divisor(21) == 7


# Entradas inválidas / casos de borda não tratados explicitamente pelo código atual.
# n = 0: range(0) é vazio, a função não retorna nada (None).
def test_r1_input_zero_returns_none():
    assert largest_divisor(0) is None


# n = 1: range(1) = [0]; 1 % 0 gera ZeroDivisionError.
def test_r1_input_one_raises_zero_division():
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


# n negativo: range(n) é vazio, a função retorna None.
def test_r1_input_negative_returns_none():
    assert largest_divisor(-5) is None
    assert largest_divisor(-1) is None


# Caminho de retorno implícito: laço termina sem return -> None.
def test_r1_loop_exhaustion_returns_none_path():
    assert largest_divisor(-100) is None
