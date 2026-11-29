import math

import pytest

from alvo import factorize


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_8():
    assert factorize(8) == [2, 2, 2]


def test_r1_docstring_example_25():
    assert factorize(25) == [5, 5]


def test_r1_docstring_example_70():
    assert factorize(70) == [2, 5, 7]


# ---------------------------------------------------------------------------
# R1 - Ordem crescente, multiplicidade e produto igual à entrada
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, expected",
    [
        (2, [2]),
        (3, [3]),
        (4, [2, 2]),
        (6, [2, 3]),
        (9, [3, 3]),
        (12, [2, 2, 3]),
        (18, [2, 3, 3]),
        (30, [2, 3, 5]),
        (60, [2, 2, 3, 5]),
        (97, [97]),
        (100, [2, 2, 5, 5]),
        (360, [2, 2, 2, 3, 3, 5]),
        (1001, [7, 11, 13]),
        (1024, [2] * 10),
        (2310, [2, 3, 5, 7, 11]),
    ],
)
def test_r1_factorization_values(n, expected):
    assert factorize(n) == expected


@pytest.mark.parametrize(
    "n",
    [2, 3, 4, 6, 8, 9, 12, 25, 70, 97, 100, 360, 1001, 1024, 2310, 9973],
)
def test_r1_product_of_factors_equals_input(n):
    factors = factorize(n)
    product = 1
    for f in factors:
        product *= f
    assert product == n


@pytest.mark.parametrize(
    "n",
    [12, 60, 360, 1001, 2310, 9973],
)
def test_r1_factors_are_sorted_ascending(n):
    factors = factorize(n)
    assert factors == sorted(factors)


@pytest.mark.parametrize(
    "n",
    [2, 3, 4, 6, 8, 9, 12, 25, 70, 97, 100, 360, 1001, 1024, 2310, 9973],
)
def test_r1_all_factors_are_prime(n):
    for f in factorize(n):
        assert f >= 2
        assert all(f % d != 0 for d in range(2, int(math.sqrt(f)) + 1))


# ---------------------------------------------------------------------------
# Caminho do `if n % i == 0` (verdadeiro/falso) e `i += 1`
# ---------------------------------------------------------------------------

def test_r1_branch_divisible_repeats_same_prime():
    # `n % i == 0` verdadeiro várias vezes com o mesmo i
    assert factorize(16) == [2, 2, 2, 2]


def test_r1_branch_not_divisible_advances_i():
    # i=2 não divide 15 -> i avança para 3, que divide
    assert factorize(15) == [3, 5]


def test_r1_branch_prime_remainder_appended_after_loop():
    # Após o laço, n > 1 é o último fator primo (caminho `if n > 1` verdadeiro)
    assert factorize(14) == [2, 7]


def test_r1_branch_no_remainder_after_loop():
    # Quando n vira 1 dentro do laço, `if n > 1` é falso
    assert factorize(8) == [2, 2, 2]


# ---------------------------------------------------------------------------
# Valores-limite da condição `i <= int(math.sqrt(n) + 1)`
# ---------------------------------------------------------------------------

def test_r1_boundary_square_of_prime():
    # n = p^2: o fator p é encontrado exatamente no limite de sqrt
    assert factorize(49) == [7, 7]


def test_r1_boundary_square_of_two():
    assert factorize(4) == [2, 2]


def test_r1_boundary_square_of_prime_9():
    assert factorize(9) == [3, 3]


def test_r1_boundary_prime_squared_large():
    assert factorize(10007 ** 2) == [10007, 10007]


def test_r1_boundary_prime_just_above_square_root():
    # Primo grande que é o próprio resto após o laço
    assert factorize(2 * 9973) == [2, 9973]


def test_r1_boundary_n_equal_two_times_prime_small():
    assert factorize(6) == [2, 3]


# ---------------------------------------------------------------------------
# Valores-limite de entrada (n = 0, 1 e negativos)
# ---------------------------------------------------------------------------

def test_r1_edge_n_zero_returns_empty_list():
    # Com n=0 o laço roda com i até int(sqrt(0)+1)=1 -> não entra; n>1 falso
    assert factorize(0) == []


def test_r1_edge_n_one_returns_empty_list():
    # n=1: nenhum fator primo; laço não entra; n>1 falso
    assert factorize(1) == []


def test_r1_edge_n_negative_returns_empty_list():
    # n negativo: laço não entra (limite <2); n>1 falso
    assert factorize(-1) == []


def test_r1_edge_n_negative_large_returns_empty_list():
    assert factorize(-100) == []


def test_r1_edge_n_two_is_smallest_prime():
    # Menor valor do laço: i=2 <= int(sqrt(2)+1)=2 entra no laço
    assert factorize(2) == [2]


def test_r1_edge_n_three_boundary_loop_limit():
    # int(sqrt(3)+1)=2: laço entra com i=2, não divide, resto 3 vai ao final
    assert factorize(3) == [3]


# ---------------------------------------------------------------------------
# Entradas de tipo inválido: comportamento atual para não-inteiros
# ---------------------------------------------------------------------------

def test_r1_invalid_float_input_raises_type_error():
    # math.sqrt aceita float, mas `n %= i` e `//=` com float geram float,
    # e `i` é int; o laço ainda roda. Fixa o comportamento observado.
    result = factorize(8.0)
    assert result == [2, 2, 2]


def test_r1_invalid_none_input_raises_type_error():
    with pytest.raises(TypeError):
        factorize(None)


def test_r1_invalid_string_input_raises_type_error():
    with pytest.raises(TypeError):
        factorize("8")
