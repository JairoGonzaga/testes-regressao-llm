"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import median


def test_g1_r1():
    # [R1/normal]
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(8.0)


def test_g2_r1():
    # [R1/normal]
    assert median([6, 5]) == pytest.approx(5.5)


def test_g3_r1():
    # [R1/normal]
    assert median([3, 1, 2, 4, 5]) == 3


def test_g4_r1():
    # [R1/normal]
    assert median([5]) == 5


def test_g5_r1():
    # [R1/normal]
    assert median([8, 1, 3, 9, 9, 2, 7]) == 7
