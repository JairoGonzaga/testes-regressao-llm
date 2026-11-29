"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import maximum


def test_g1_r1():
    # [R1/normal]
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_g2_r1():
    # [R1/normal]
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_g3_r1():
    # [R1/normal]
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_g4_r1():
    # [R1/normal]
    assert maximum([123, -123, 20, 0, 1, 2, -3], 3) == [2, 20, 123]


def test_g5_r1():
    # [R1/normal]
    assert maximum([-123, 20, 0, 1, 2, -3], 4) == [0, 1, 2, 20]


def test_g6_r1():
    # [R1/normal]
    assert maximum([5, 15, 0, 3, -13, -8, 0], 7) == [-13, -8, 0, 0, 3, 5, 15]


def test_g7_r1():
    # [R1/normal]
    assert maximum([-1, 0, 2, 5, 3, -10], 2) == [3, 5]


def test_g8_r1():
    # [R1/normal]
    assert maximum([1, 0, 5, -7], 1) == [5]


def test_g9_r1():
    # [R1/normal]
    assert maximum([4, -4], 2) == [-4, 4]


def test_g10_r1():
    # [R1/normal]
    assert maximum([-10, 10], 2) == [-10, 10]


def test_g11_r1():
    # [R1/normal]
    assert maximum([1, 2, 3, -23, 243, -400, 0], 0) == []
