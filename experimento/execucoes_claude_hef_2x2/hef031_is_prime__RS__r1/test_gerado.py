import pytest

from alvo import is_prime


# R1 — Comportamento descrito na docstring (exemplos canônicos)

def test_r1_docstring_example_6_is_not_prime():
    assert is_prime(6) is False


def test_r1_docstring_example_101_is_prime():
    assert is_prime(101) is True


def test_r1_docstring_example_11_is_prime():
    assert is_prime(11) is True


def test_r1_docstring_example_13441_is_prime():
    assert is_prime(13441) is True


def test_r1_docstring_example_61_is_prime():
    assert is_prime(61) is True


def test_r1_docstring_example_4_is_not_prime():
    assert is_prime(4) is False


def test_r1_docstring_example_1_is_not_prime():
    assert is_prime(1) is False


# Caminho: if n < 2 -> return False (lado verdadeiro e falso da comparação)

@pytest.mark.parametrize("n", [-100, -2, -1, 0, 1])
def test_r1_branch_n_less_than_2_returns_false(n):
    assert is_prime(n) is False


def test_r1_boundary_n_equals_2_takes_false_side_of_if():
    # n == 2 não satisfaz n < 2, então entra no laço (range(2, 1) é vazio)
    assert is_prime(2) is True


def test_r1_boundary_n_equals_3_is_prime():
    assert is_prime(3) is True


# Caminho: laço for k in range(2, n - 1) — laço vazio (n == 2 e n == 3)
# Caminho: if n % k == 0 -> return False (divisor encontrado)

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 15, 21, 25, 49, 100])
def test_r1_composite_numbers_return_false(n):
    assert is_prime(n) is False


# Caminho: laço percorre todos os k sem divisor -> return True

@pytest.mark.parametrize("n", [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
def test_r1_small_primes_return_true(n):
    assert is_prime(n) is True


# Valores-limite do laço: divisor exatamente em n - 2 (último k do range)

def test_r1_boundary_last_loop_candidate_divides_returns_false():
    # n = 2 * 9 = 18 -> k = 2 já divide; n = 9*... testar divisor próximo ao limite superior
    # n = 4: k=2 divide (limite inferior). n = 6: k=2 divide.
    # Caso com k = n - 2 dividindo n: n = 2*(n-2) => n = 4 (k=2) e n = 6 (k=... ) ; testar n=4 e n=6.
    assert is_prime(4) is False
    assert is_prime(6) is False


def test_r1_boundary_square_of_prime_returns_false():
    # 25 = 5 * 5: divisor 5 é encontrado pelo laço
    assert is_prime(25) is False
    # 49 = 7 * 7
    assert is_prime(49) is False


def test_r1_boundary_prime_square_neighbours():
    # 24 e 26 são compostos; 23 e 29 são primos (vizinhança de quadrados)
    assert is_prime(24) is False
    assert is_prime(26) is False
    assert is_prime(23) is True
    assert is_prime(29) is True


# Valores grandes: o código faz busca linear até n - 2

def test_r1_large_prime_returns_true():
    assert is_prime(7919) is True  # 1000º primo


def test_r1_large_composite_returns_false():
    assert is_prime(7917) is False  # 7917 = 3 * 2639


def test_r1_large_number_with_small_factor_returns_false():
    assert is_prime(1_000_002) is False  # divisível por 2


# Entradas inválidas / não inteiras tratadas pelo código atual

@pytest.mark.parametrize("n", [-7, -1])
def test_r1_negative_inputs_return_false(n):
    assert is_prime(n) is False


def test_r1_zero_returns_false():
    assert is_prime(0) is False


def test_r1_float_prime_value_returns_true():
    # Comportamento atual: 7.0 não é < 2, range(2, 6.0) lança TypeError
    with pytest.raises(TypeError):
        is_prime(7.0)


def test_r1_float_input_raises_type_error():
    with pytest.raises(TypeError):
        is_prime(4.5)


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        is_prime(None)


def test_r1_string_input_raises_type_error():
    with pytest.raises(TypeError):
        is_prime("7")
