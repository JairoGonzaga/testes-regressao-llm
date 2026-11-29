"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import compare


def test_g1_r1():
    # [R1/normal]
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_g2_r1():
    # [R1/normal]
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_g3_r1():
    # [R1/normal]
    assert compare([1, 2, 3], [-1, -2, -3]) == [2, 4, 6]


def test_g4_r1():
    # [R1/normal]
    assert compare([1, 2, 3, 5], [-1, 2, 3, 4]) == [2, 0, 0, 1]


def test_g5_r1():
    # [R1/normal]
    assert compare([0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]) == [0, 0, 0, 0, 0, 0]
