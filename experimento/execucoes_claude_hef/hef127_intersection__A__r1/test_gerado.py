import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (samples de entrada/saída)
# ---------------------------------------------------------------------------

def test_r1_samples_adjacent_intervals_touch_at_point_returns_no():
    # Interseção (2, 2) tem comprimento 0 -> não é primo
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_samples_intersection_length_two_returns_no():
    # Interseção (0, 1) tem comprimento 1 -> não é primo
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_samples_intersection_length_prime_returns_yes():
    # Interseção (-3, -1) tem comprimento 2 -> primo
    assert intersection((-3, -1), (-5, 5)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Exemplo descrito no texto: intersecção (2, 3) de (1,3) e (2,4), comprimento 1
# ---------------------------------------------------------------------------

def test_r1_text_example_length_one_not_prime_returns_no():
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Retorno "YES" quando o comprimento da interseção é primo
# ---------------------------------------------------------------------------

def test_r1_prime_length_two_returns_yes():
    # (0, 2) ∩ (1, 5) = (1, 2) -> comprimento 1? Use interseção (0, 3) ∩ (1, 10) = (1, 3) -> comprimento 2
    assert intersection((0, 3), (1, 10)) == "YES"


def test_r1_prime_length_three_returns_yes():
    # (0, 5) ∩ (2, 10) = (2, 5) -> comprimento 3
    assert intersection((0, 5), (2, 10)) == "YES"


def test_r1_prime_length_five_returns_yes():
    # (0, 10) ∩ (3, 20) = (3, 10) -> comprimento 7 (primo)
    assert intersection((0, 10), (3, 20)) == "YES"


def test_r1_prime_length_seven_returns_yes():
    # (0, 7) ∩ (0, 7) -> comprimento 7 (primo)
    assert intersection((0, 7), (0, 7)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Retorno "NO" quando o comprimento da interseção não é primo
# ---------------------------------------------------------------------------

def test_r1_composite_length_four_returns_no():
    # (0, 4) ∩ (0, 10) = (0, 4) -> comprimento 4 (composto)
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_composite_length_nine_returns_no():
    # (0, 9) ∩ (0, 9) -> comprimento 9 (composto)
    assert intersection((0, 9), (0, 9)) == "NO"


def test_r1_length_one_not_prime_returns_no():
    # (0, 1) ∩ (0, 5) = (0, 1) -> comprimento 1 (não é primo)
    assert intersection((0, 1), (0, 5)) == "NO"


def test_r1_length_zero_not_prime_returns_no():
    # Pontos coincidentes: comprimento 0 (não é primo)
    assert intersection((2, 2), (2, 2)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Retorno "NO" quando os intervalos não se intersectam
# ---------------------------------------------------------------------------

def test_r1_disjoint_intervals_returns_no():
    assert intersection((0, 1), (5, 10)) == "NO"


def test_r1_disjoint_intervals_reversed_order_returns_no():
    assert intersection((5, 10), (0, 1)) == "NO"


def test_r1_disjoint_negative_intervals_returns_no():
    assert intersection((-10, -5), (0, 3)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Fronteiras: intervalos fechados, então tocar em um ponto gera comprimento 0
# ---------------------------------------------------------------------------

def test_r1_boundary_touching_at_single_point_returns_no():
    # Intervalos fechados: (1, 2) e (2, 3) se tocam em 2 -> comprimento 0
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_boundary_touching_at_single_point_reversed_returns_no():
    assert intersection((2, 3), (1, 2)) == "NO"


def test_r1_boundary_adjacent_integer_gap_returns_no():
    # (0, 1) e (2, 3) não se intersectam -> "NO"
    assert intersection((0, 1), (2, 3)) == "NO"


def test_r1_boundary_closed_intervals_include_endpoints_returns_yes():
    # Intervalos fechados: (0, 3) ∩ (0, 5) = (0, 3) -> comprimento 3 (primo)
    assert intersection((0, 3), (0, 5)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Intervalo contido em outro
# ---------------------------------------------------------------------------

def test_r1_one_interval_contained_in_another_prime_length_returns_yes():
    # (2, 4) ⊂ (0, 10) -> interseção (2, 4) -> comprimento 2 (primo)
    assert intersection((2, 4), (0, 10)) == "YES"


def test_r1_one_interval_contained_in_another_composite_length_returns_no():
    # (0, 5) ⊂ (-1, 10) -> interseção (0, 5) -> comprimento 5 (primo) ... usar (0,4): comprimento 4
    assert intersection((0, 4), (-1, 10)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Números negativos
# ---------------------------------------------------------------------------

def test_r1_negative_intervals_prime_length_returns_yes():
    # (-5, 5) ∩ (-3, -1) = (-3, -1) -> comprimento 2 (primo)
    assert intersection((-5, 5), (-3, -1)) == "YES"


def test_r1_negative_intervals_composite_length_returns_no():
    # (-10, -6) ∩ (-10, -2) = (-10, -6) -> comprimento 4 (composto)
    assert intersection((-10, -6), (-10, -2)) == "NO"


def test_r1_intervals_crossing_zero_prime_length_returns_yes():
    # (-2, 2) ∩ (0, 5) = (0, 2) -> comprimento 2 (primo)
    assert intersection((-2, 2), (0, 5)) == "YES"
