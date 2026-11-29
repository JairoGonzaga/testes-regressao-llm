import pytest

from alvo import car_race_collision


# R1 — Número de colisões é n**2 (n carros em cada sentido, cada par colide uma vez)

def test_r1_zero_cars_gives_zero_collisions():
    assert car_race_collision(0) == 0


def test_r1_one_car_each_way_gives_one_collision():
    assert car_race_collision(1) == 1


def test_r1_two_cars_each_way_gives_four_collisions():
    assert car_race_collision(2) == 4


def test_r1_three_cars_each_way_gives_nine_collisions():
    assert car_race_collision(3) == 9


def test_r1_ten_cars_each_way_gives_hundred_collisions():
    assert car_race_collision(10) == 100


def test_r1_large_n_matches_square():
    n = 1000
    assert car_race_collision(n) == 1_000_000


def test_r1_result_is_integer_type():
    result = car_race_collision(5)
    assert isinstance(result, int)
    assert result == 25


def test_r1_is_quadratic_growth_between_consecutive_values():
    # Diferença entre n+1 e n deve ser 2n+1 (propriedade de n**2)
    for n in range(0, 20):
        assert car_race_collision(n + 1) - car_race_collision(n) == 2 * n + 1


def test_r1_boundary_just_above_zero():
    assert car_race_collision(1) == 1
    assert car_race_collision(0) != 1


def test_r1_negative_input_returns_square_of_negative():
    # Comportamento atual não valida entrada: (-n)**2 == n**2
    assert car_race_collision(-1) == 1
    assert car_race_collision(-3) == 9


def test_r1_negative_zero_boundary():
    assert car_race_collision(-0) == 0
