"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import pluck


def test_g1_r1():
    # [R1/normal]
    assert pluck([4, 2, 3]) == [2, 1]


def test_g2_r1():
    # [R1/normal]
    assert pluck([1, 2, 3]) == [2, 1]


def test_g3_r1():
    # [R1/normal]
    assert pluck([7, 6, 7, 1]) == [6, 1]


def test_g4_r1():
    # [R1/normal]
    assert pluck([9, 8, 10, 4, 7]) == [4, 3]


def test_g5_r1():
    # [R1/fronteira]
    assert pluck([2]) == [2, 0]


def test_g6_r1():
    # [R1/normal]
    assert pluck([3, 5, 12]) == [12, 2]


def test_g7_r2():
    # [R2/normal]
    assert pluck([5, 4, 8, 4, 8]) == [4, 1]


def test_g8_r2():
    # [R2/normal]
    assert pluck([6, 2, 2]) == [2, 1]


def test_g9_r2():
    # [R2/normal]
    assert pluck([1, 10, 3, 10]) == [10, 1]


def test_g10_r3():
    # [R3/fronteira]
    assert pluck([]) == []


def test_g11_r3():
    # [R3/normal]
    assert pluck([7, 9, 7, 1]) == []


def test_g12_r3():
    # [R3/fronteira]
    assert pluck([1]) == []


def test_g13_r4():
    # [R4/normal]
    assert pluck([5, 0, 3, 0, 4, 2]) == [0, 1]


def test_g14_r4():
    # [R4/normal]
    assert pluck([1, 2, 3, 0, 5, 3]) == [0, 3]


def test_g15_r4():
    # [R4/fronteira]
    assert pluck([0]) == [0, 0]
