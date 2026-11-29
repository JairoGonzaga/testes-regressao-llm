"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sum_squares


def test_g1_r1():
    # [R1/normal]
    assert sum_squares([1, 2, 3]) == 6


def test_g2_r1():
    # [R1/normal]
    assert sum_squares([1, 4, 9]) == 14


def test_g3_r1():
    # [R1/normal]
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_g4_r1():
    # [R1/normal]
    assert sum_squares([-56, -99, 1, 0, -2]) == 3030


def test_g5_r1():
    # [R1/normal]
    assert sum_squares([-16, -9, -2, 36, 36, 26, -20, 25, -40, 20, -4, 12, -26, 35, 37]) == -14196


def test_g6_r1():
    # [R1/normal]
    assert sum_squares([-1, -3, 17, -1, -15, 13, -1, 14, -14, -12, -5, 14, -14, 6, 13, 11, 16, 16, 4, 10]) == -1448


def test_g7_r1():
    # [R1/normal]
    assert sum_squares([]) == 0


def test_g8_r1():
    # [R1/normal]
    assert sum_squares([1, 1, 1, 1, 1, 1, 1, 1, 1]) == 9


def test_g9_r1():
    # [R1/normal]
    assert sum_squares([-1, -1, -1, -1, -1, -1, -1, -1, -1]) == -3


def test_g10_r1():
    # [R1/normal]
    assert sum_squares([0]) == 0


def test_g11_r1():
    # [R1/normal]
    assert sum_squares([-1, 0, 0, 0, 0, 0, 0, 0, -1]) == 0
