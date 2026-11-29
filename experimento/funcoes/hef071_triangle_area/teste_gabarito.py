"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import triangle_area


def test_g1_r1():
    # [R1/normal]
    assert triangle_area(3, 4, 5) == pytest.approx(6.0)


def test_g2_r1():
    # [R1/normal]
    assert triangle_area(4, 8, 5) == pytest.approx(8.18)


def test_g3_r1():
    # [R1/normal]
    assert triangle_area(2, 2, 2) == pytest.approx(1.73)


def test_g4_r1():
    # [R1/normal]
    assert triangle_area(10, 5, 7) == pytest.approx(16.25)


def test_g5_r1():
    # [R1/normal]
    assert triangle_area(1, 1, 1) == pytest.approx(0.43)


def test_g6_r1():
    # [R1/normal]
    assert triangle_area(1, 2, 10) == -1


def test_g7_r1():
    # [R1/normal]
    assert triangle_area(1, 2, 3) == -1


def test_g8_r1():
    # [R1/normal]
    assert triangle_area(2, 6, 3) == -1


def test_g9_r1():
    # [R1/normal]
    assert triangle_area(2, 2, 10) == -1
