"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import fruit_distribution


def test_g1_r1():
    # [R1/normal]
    assert fruit_distribution('5 apples and 6 oranges', 19) == 8


def test_g2_r1():
    # [R1/normal]
    assert fruit_distribution('5 apples and 6 oranges', 21) == 10


def test_g3_r1():
    # [R1/normal]
    assert fruit_distribution('0 apples and 1 oranges', 3) == 2


def test_g4_r1():
    # [R1/normal]
    assert fruit_distribution('1 apples and 0 oranges', 3) == 2


def test_g5_r1():
    # [R1/normal]
    assert fruit_distribution('2 apples and 3 oranges', 100) == 95


def test_g6_r1():
    # [R1/normal]
    assert fruit_distribution('2 apples and 3 oranges', 5) == 0


def test_g7_r1():
    # [R1/normal]
    assert fruit_distribution('1 apples and 100 oranges', 120) == 19
