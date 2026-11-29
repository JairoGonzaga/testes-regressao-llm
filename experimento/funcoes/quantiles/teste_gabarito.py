"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import quantiles, StatisticsError


def test_g1_r1():
    # [R1/normal]
    assert quantiles([1, 2, 3, 4]) == [1.25, 2.5, 3.75]


def test_g2_r1():
    # [R1/normal]
    assert quantiles([4, 1, 3, 2]) == [1.25, 2.5, 3.75]


def test_g3_r1():
    # [R1/fronteira]
    assert quantiles([1, 2, 3], n=1) == []


def test_g4_r1():
    # [R1/normal]
    assert quantiles([10, 20, 30, 40, 50], n=2) == [30.0]


def test_g5_r2():
    # [R2/invalida]
    with pytest.raises(StatisticsError):
        quantiles([1, 2, 3], n=0)


def test_g6_r2():
    # [R2/invalida]
    with pytest.raises(StatisticsError):
        quantiles([1, 2, 3], n=-3)


def test_g7_r2():
    # [R2/invalida]
    with pytest.raises(StatisticsError):
        quantiles([], n=0)


def test_g8_r3():
    # [R3/invalida]
    with pytest.raises(StatisticsError):
        quantiles([])


def test_g9_r3():
    # [R3/invalida]
    with pytest.raises(StatisticsError):
        quantiles([7])


def test_g10_r3():
    # [R3/fronteira]
    assert quantiles([7, 9]) == [6.5, 8.0, 9.5]


def test_g11_r4():
    # [R4/normal]
    assert quantiles([1, 2, 3, 4, 5, 6, 7]) == [2.0, 4.0, 6.0]


def test_g12_r4():
    # [R4/normal]
    assert quantiles([1, 2, 4, 8, 16, 32], n=4) == [1.75, 6.0, 20.0]


def test_g13_r4():
    # [R4/normal]
    assert quantiles([9, 1, 7, 3, 20], n=3) == [3.0, 9.0]


def test_g14_r4():
    # [R4/fronteira]
    assert quantiles([1, 2], n=4) == [0.75, 1.5, 2.25]


def test_g15_r4():
    # [R4/fronteira]
    assert quantiles([10, 20, 30], n=8) == [5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0]


def test_g16_r4():
    # [R4/normal]
    assert quantiles([1, 3, 5, 7, 9, 11, 13, 15, 17], n=10) == [1.0, 3.0, 5.0, 7.0, 9.0, 11.0, 13.0, 15.0, 17.0]


def test_g17_r4():
    # [R4/normal]
    assert quantiles([0, 8], n=2) == [4.0]


def test_g18_r5():
    # [R5/normal]
    assert quantiles([1, 2, 3, 4, 5], method='inclusive') == [2.0, 3.0, 4.0]


def test_g19_r5():
    # [R5/normal]
    assert quantiles([0, 1, 5, 6, 40], n=8, method='inclusive') == [0.5, 1.0, 3.0, 5.0, 5.5, 6.0, 23.0]


def test_g20_r5():
    # [R5/fronteira]
    assert quantiles([3, 7], n=4, method='inclusive') == [4.0, 5.0, 6.0]


def test_g21_r5():
    # [R5/normal]
    assert quantiles([1, 2, 3, 4], n=3, method='inclusive') == [2.0, 3.0]


def test_g22_r6():
    # [R6/invalida]
    with pytest.raises(ValueError):
        quantiles([1, 2, 3], method='median')


def test_g23_r6():
    # [R6/invalida]
    with pytest.raises(ValueError):
        quantiles([1, 2, 3], method='Exclusive')


def test_g24_r7():
    # [R7/normal]
    assert quantiles([2, 2], n=2) == [2.0]


def test_g25_r7():
    # [R7/normal]
    assert quantiles([0.5, 1.5, 2.5, 3.5]) == [0.75, 2.0, 3.25]
