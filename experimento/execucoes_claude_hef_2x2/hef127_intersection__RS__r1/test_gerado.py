import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (input/output samples)
# ---------------------------------------------------------------------------

def test_r1_sample_adjacent_intervals_no_overlap_point_returns_no():
    # (1,2) e (2,3): interseção é um ponto, length = 0 -> NO
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_sample_negative_intersection_length_two_crossing_zero_returns_no():
    # (-1,1) e (0,4): interseção (0,1), length = 1 -> não primo -> NO
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_sample_negative_coordinates_prime_length_returns_yes():
    # (-3,-1) e (-5,5): interseção (-3,-1), length = 2 -> primo -> YES
    assert intersection((-3, -1), (-5, 5)) == "YES"


def test_r1_docstring_example_length_one_returns_no():
    # Exemplo da docstring: (1,3) e (2,4) -> interseção (2,3), length 1 -> NO
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: intervalos não se intersectam (length <= 0) -> NO
# ---------------------------------------------------------------------------

def test_r1_disjoint_intervals_first_left_returns_no():
    assert intersection((1, 2), (5, 7)) == "NO"


def test_r1_disjoint_intervals_first_right_returns_no():
    assert intersection((5, 7), (1, 2)) == "NO"


def test_r1_disjoint_intervals_with_negative_coordinates_returns_no():
    assert intersection((-10, -5), (0, 3)) == "NO"


def test_r1_touching_at_single_point_length_zero_returns_no():
    # l == r -> length == 0, borda do "length > 0"
    assert intersection((0, 5), (5, 10)) == "NO"


def test_r1_touching_at_single_point_reversed_order_returns_no():
    assert intersection((5, 10), (0, 5)) == "NO"


def test_r1_identical_single_point_intervals_returns_no():
    assert intersection((4, 4), (4, 4)) == "NO"


def test_r1_point_interval_inside_other_interval_returns_no():
    # interseção é (3,3), length 0 -> NO
    assert intersection((3, 3), (1, 5)) == "NO"


def test_r1_point_interval_outside_other_interval_returns_no():
    assert intersection((10, 10), (1, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: length > 0 e is_prime(length) True -> YES
# ---------------------------------------------------------------------------

def test_r1_length_two_is_prime_returns_yes():
    # length = 2 é o menor primo, caso de borda do "num == 2"
    assert intersection((0, 2), (0, 5)) == "YES"


def test_r1_length_three_prime_returns_yes():
    assert intersection((0, 3), (0, 10)) == "YES"


def test_r1_length_five_prime_returns_yes():
    assert intersection((1, 6), (0, 10)) == "YES"


def test_r1_length_seven_prime_returns_yes():
    assert intersection((0, 7), (-2, 7)) == "YES"


def test_r1_length_prime_with_identical_intervals_returns_yes():
    # intervalos idênticos: length = end - start
    assert intersection((0, 11), (0, 11)) == "YES"


def test_r1_length_prime_with_negative_coordinates_returns_yes():
    assert intersection((-7, 0), (-10, -1)) == "YES"


def test_r1_length_prime_large_returns_yes():
    assert intersection((0, 97), (-5, 200)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Caminho: length > 0 e is_prime(length) False -> NO
# ---------------------------------------------------------------------------

def test_r1_length_one_not_prime_returns_no():
    # length = 1: is_prime retorna False (num == 1)
    assert intersection((0, 1), (0, 10)) == "NO"


def test_r1_length_four_composite_returns_no():
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_length_six_composite_returns_no():
    assert intersection((0, 6), (-1, 10)) == "NO"


def test_r1_length_nine_composite_returns_no():
    assert intersection((0, 9), (0, 9)) == "NO"


def test_r1_length_square_of_prime_returns_no():
    # 25 = 5 * 5
    assert intersection((0, 25), (0, 100)) == "NO"


def test_r1_length_composite_large_returns_no():
    # 100 é composto
    assert intersection((0, 100), (-50, 200)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Simetria: a ordem dos intervalos não altera o resultado
# ---------------------------------------------------------------------------

def test_r1_symmetry_prime_result_swapped_arguments():
    assert intersection((-3, -1), (-5, 5)) == intersection((-5, 5), (-3, -1))


def test_r1_symmetry_no_result_swapped_arguments():
    assert intersection((1, 3), (2, 4)) == intersection((2, 4), (1, 3))


# ---------------------------------------------------------------------------
# R1 — Caminho de is_prime: valores 0 e 1 (ramo "num == 1 or num == 0")
# ---------------------------------------------------------------------------

def test_r1_length_zero_via_full_overlap_returns_no():
    # length == 0 é barrado antes de is_prime pelo "length > 0"
    assert intersection((2, 2), (0, 10)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Entradas com tipos/valores fora da especificação (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_invalid_start_greater_than_end_first_interval_returns_no():
    # Especificação exige start <= end; o código atual, com start > end,
    # produz r - l negativo -> "NO".
    assert intersection((5, 1), (0, 10)) == "NO"


def test_r1_invalid_start_greater_than_end_second_interval_returns_no():
    assert intersection((0, 10), (5, 1)) == "NO"


def test_r1_float_coordinates_length_prime_returns_yes():
    # Código opera com aritmética genérica; 2.0 é primo para o is_prime?
    # is_prime(2.0): 2.0 != 2 (int), entra no laço range(2, 2.0) -> TypeError.
    # Por isso o comportamento com float é tratado no teste abaixo.
    with pytest.raises(TypeError):
        intersection((0.0, 2.0), (0.0, 5.0))


def test_r1_non_integer_input_raises_type_error():
    # range() não aceita float no laço de is_prime.
    with pytest.raises(TypeError):
        intersection((0, 2.5), (0, 5))
