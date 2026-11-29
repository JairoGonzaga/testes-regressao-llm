"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import find_zero


def test_g1_r1():
    # [R1/normal]
    assert find_zero([-10, -2]) == pytest.approx(-5.000000000058208)


def test_g2_r1():
    # [R1/normal]
    assert find_zero([-3, -6, -7, 7]) == pytest.approx(1.6679422343731858)


def test_g3_r1():
    # [R1/normal]
    assert find_zero([8, 3]) == pytest.approx(-2.666666666686069)


def test_g4_r1():
    # [R1/normal]
    assert find_zero([-10, -8]) == pytest.approx(-1.2500000000582077)


def test_g5_r1():
    # [R1/normal]
    assert find_zero([-3, 6, 9, -10]) == pytest.approx(-0.6685768984025344)


def test_g6_r1():
    # [R1/normal]
    assert find_zero([10, 7, 3, -3]) == pytest.approx(2.4815587521297857)


def test_g7_r1():
    # [R1/normal]
    assert find_zero([8, -2, -10, -5, 3, 1, -2, -6]) == pytest.approx(0.7057115506613627)


def test_g8_r1():
    # [R1/normal]
    assert find_zero([1, -7, -8, 2]) == pytest.approx(-0.8446386614232324)


def test_g9_r1():
    # [R1/normal]
    assert find_zero([-9, 4, 7, -7, 2, -8]) == pytest.approx(-0.8164280389901251)


def test_g10_r1():
    # [R1/normal]
    assert find_zero([10, 9, 1, 8, -4, -8]) == pytest.approx(-0.8227368473890238)


def test_g11_r1():
    # [R1/normal]
    assert find_zero([-3, -1]) == pytest.approx(-3.0000000000582077)


def test_g12_r1():
    # [R1/normal]
    assert find_zero([-3, -7]) == pytest.approx(-0.42857142857974395)


def test_g13_r1():
    # [R1/normal]
    assert find_zero([-2, 4, 10, 1, -5, 1, 1, -4]) == pytest.approx(-0.86899654957233)


def test_g14_r1():
    # [R1/normal]
    assert find_zero([10, -8, 9, 10, -5, 7]) == pytest.approx(-1.0731038876692764)


def test_g15_r1():
    # [R1/normal]
    assert find_zero([-5, 4, 2, -2]) == pytest.approx(-1.4836825707461685)


def test_g16_r1():
    # [R1/normal]
    assert find_zero([1, -9, -3, -9]) == pytest.approx(0.10615823022089899)


def test_g17_r1():
    # [R1/normal]
    assert find_zero([2, -2, -8, -4, 8, 1]) == pytest.approx(0.38501966872718185)


def test_g18_r1():
    # [R1/normal]
    assert find_zero([10, 5, 2, 10]) == pytest.approx(-0.8933422100380994)


def test_g19_r1():
    # [R1/normal]
    assert find_zero([-6, -2, -6, -3, 7, 7, -2, 8]) == pytest.approx(0.9600705468910746)


def test_g20_r1():
    # [R1/normal]
    assert find_zero([8, 2, 1, -3, -6, 6, 5, -8]) == pytest.approx(1.1312649988103658)


def test_g21_r1():
    # [R1/normal]
    assert find_zero([-7, -6]) == pytest.approx(-1.1666666666860692)


def test_g22_r1():
    # [R1/normal]
    assert find_zero([3, 9, -8, 2]) == pytest.approx(-0.2661688190419227)


def test_g23_r1():
    # [R1/normal]
    assert find_zero([9, 4, 6, -2, 7, -10, -7, 7]) == pytest.approx(-1.2858021691790782)


def test_g24_r1():
    # [R1/normal]
    assert find_zero([10, 1, -7, -1, 3, -5]) == pytest.approx(1.0328693957999349)


def test_g25_r1():
    # [R1/normal]
    assert find_zero([-10, -2, 6, -5, 6, -7, 10, -1]) == pytest.approx(-0.7015198637964204)


def test_g26_r1():
    # [R1/normal]
    assert find_zero([-6, 1, -5, 7]) == pytest.approx(1.1949840254965238)


def test_g27_r1():
    # [R1/normal]
    assert find_zero([9, 1]) == pytest.approx(-9.000000000058208)


def test_g28_r1():
    # [R1/normal]
    assert find_zero([-10, -7, 1, -1, -3, -9, -3, 8]) == pytest.approx(1.5114667361485772)


def test_g29_r1():
    # [R1/normal]
    assert find_zero([-8, 5]) == pytest.approx(1.599999999976717)


def test_g30_r1():
    # [R1/normal]
    assert find_zero([7, -6]) == pytest.approx(1.1666666666278616)


def test_g31_r1():
    # [R1/normal]
    assert find_zero([1, 1]) == pytest.approx(-1.0)


def test_g32_r1():
    # [R1/normal]
    assert find_zero([-4, -4, 7, 4]) == pytest.approx(-2.0)


def test_g33_r1():
    # [R1/normal]
    assert find_zero([3, -3, -2, -5, -7, 2]) == pytest.approx(-1.0)
