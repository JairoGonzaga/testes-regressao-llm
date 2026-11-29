import pytest

from alvo import is_prime


# R1 — Comportamento descrito na docstring (exemplos canônicos)

def test_r1_six_is_not_prime():
    assert is_prime(6) is False


def test_r1_101_is_prime():
    assert is_prime(101) is True


def test_r1_11_is_prime():
    assert is_prime(11) is True


def test_r1_13441_is_prime():
    assert is_prime(13441) is True


def test_r1_61_is_prime():
    assert is_prime(61) is True


def test_r1_four_is_not_prime():
    assert is_prime(4) is False


def test_r1_one_is_not_prime():
    assert is_prime(1) is False


# R1 — Caminho `if n < 2: return False` — valores-limite dos dois lados

@pytest.mark.parametrize("n", [-100, -2, -1, 0, 1])
def test_r1_numbers_below_two_return_false(n):
    assert is_prime(n) is False


def test_r1_boundary_just_below_two_returns_false():
    # n = 1 é o último valor do ramo `n < 2`
    assert is_prime(1) is False


def test_r1_boundary_two_leaves_guard_and_returns_true():
    # n = 2 é o primeiro valor fora do ramo `n < 2`; o laço range(2, 1) é vazio
    assert is_prime(2) is True


# R1 — Caminho do laço: divisor encontrado (return False dentro do for)

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 15, 25, 49, 100])
def test_r1_composite_numbers_return_false(n):
    assert is_prime(n) is False


def test_r1_square_of_prime_detected_as_composite():
    # 9 = 3 * 3: divisor no meio do intervalo do laço
    assert is_prime(9) is False


def test_r1_even_composite_detected_at_first_iteration():
    # 4 = 2 * 2: divisor k = 2 é o primeiro valor do laço
    assert is_prime(4) is False


def test_r1_large_composite_detected():
    assert is_prime(13441 * 3) is False  # 40323


# R1 — Caminho do laço: nenhum divisor encontrado (return True ao final)

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
def test_r1_small_primes_return_true(n):
    assert is_prime(n) is True


def test_r1_loop_not_executed_for_two():
    # range(2, 1) é vazio: nenhum divisor é testado e o retorno é True
    assert is_prime(2) is True


def test_r1_loop_runs_once_for_three():
    # range(2, 2) é vazio: 3 é primo
    assert is_prime(3) is True


def test_r1_loop_checks_only_up_to_n_minus_2():
    # range(2, n - 1) não inclui n - 1; para n = 3 o único k testado é nenhum
    assert is_prime(3) is True


# R1 — Retornos são exatamente booleanos

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 6, 11, 61, 101])
def test_r1_returns_bool_type(n):
    assert isinstance(is_prime(n), bool)


# R1 — Entradas inválidas / tipos não inteiros
# O código atual não valida tipos: fixamos o comportamento observado.

def test_r1_float_integer_value_raises_type_error_in_range():
    # range() exige inteiros; float levanta TypeError ao montar o laço
    with pytest.raises(TypeError):
        is_prime(7.0)


def test_r1_float_non_integer_raises_type_error():
    with pytest.raises(TypeError):
        is_prime(7.5)


def test_r1_none_raises_type_error():
    with pytest.raises(TypeError):
        is_prime(None)


def test_r1_string_raises_type_error():
    with pytest.raises(TypeError):
        is_prime("7")
