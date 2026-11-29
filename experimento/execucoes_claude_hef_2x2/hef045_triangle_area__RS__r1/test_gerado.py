import pytest

from alvo import triangle_area


# R1: area = a * h / 2.0 (exemplo da docstring)

def test_r1_docstring_example_returns_7_5():
    assert triangle_area(5, 3) == 7.5


def test_r1_returns_float_type_for_int_inputs():
    result = triangle_area(5, 3)
    assert isinstance(result, float)


def test_r1_formula_base_times_height_over_two():
    assert triangle_area(10, 4) == 20.0


def test_r1_odd_product_produces_half_fraction():
    assert triangle_area(3, 3) == 4.5


def test_r1_unit_inputs():
    assert triangle_area(1, 1) == 0.5


def test_r1_zero_base_returns_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_zero_height_returns_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_both_zero_returns_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_negative_base_returns_negative_area():
    assert triangle_area(-5, 3) == -7.5


def test_r1_negative_height_returns_negative_area():
    assert triangle_area(5, -3) == -7.5


def test_r1_both_negative_returns_positive_area():
    assert triangle_area(-5, -3) == 7.5


def test_r1_float_inputs():
    assert triangle_area(2.5, 4.0) == 5.0


def test_r1_large_values():
    assert triangle_area(1_000_000, 2_000_000) == 1_000_000_000_000.0


def test_r1_very_small_float_values():
    assert triangle_area(1e-6, 1e-6) == pytest.approx(5e-13)


def test_r1_commutative_in_inputs():
    assert triangle_area(7, 3) == triangle_area(3, 7)


def test_r1_result_is_half_of_product():
    a, h = 9, 4
    assert triangle_area(a, h) == (a * h) / 2.0


def test_r1_non_numeric_base_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area("5", 3)


def test_r1_non_numeric_height_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, "3")


def test_r1_none_base_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 3)


def test_r1_none_height_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, None)


def test_r1_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area(5)


def test_r1_no_arguments_raises_type_error():
    with pytest.raises(TypeError):
        triangle_area()
