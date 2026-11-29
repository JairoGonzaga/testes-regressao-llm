"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sum_squares


def test_g1_r1():
    # [R1/normal]
    assert sum_squares([1, 2, 3]) == 14


def test_g2_r1():
    # [R1/normal]
    assert sum_squares([1.0, 2, 3]) == 14


def test_g3_r1():
    # [R1/normal]
    assert sum_squares([1, 3, 5, 7]) == 84


def test_g4_r1():
    # [R1/normal]
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_g5_r1():
    # [R1/normal]
    assert sum_squares([-2.4, 1, 1]) == 6


def test_g6_r1():
    # [R1/normal]
    assert sum_squares([100, 1, 15, 2]) == 10230


def test_g7_r1():
    # [R1/normal]
    assert sum_squares([10000, 10000]) == 200000000


def test_g8_r1():
    # [R1/normal]
    assert sum_squares([-1.4, 4.6, 6.3]) == 75


def test_g9_r1():
    # [R1/normal]
    assert sum_squares([-1.4, 17.9, 18.9, 19.9]) == 1086


def test_g10_r1():
    # [R1/normal]
    assert sum_squares([-1]) == 1


def test_g11_r1():
    # [R1/normal]
    assert sum_squares([-1, 1, 0]) == 2


def test_g12_r1():
    # [R1/normal]
    assert sum_squares([0]) == 0
