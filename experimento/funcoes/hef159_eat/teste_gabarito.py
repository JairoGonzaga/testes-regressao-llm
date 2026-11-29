"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import eat


def test_g1_r1():
    # [R1/normal]
    assert eat(5, 6, 10) == [11, 4]


def test_g2_r1():
    # [R1/normal]
    assert eat(4, 8, 9) == [12, 1]


def test_g3_r1():
    # [R1/normal]
    assert eat(1, 10, 10) == [11, 0]


def test_g4_r1():
    # [R1/normal]
    assert eat(2, 11, 5) == [7, 0]


def test_g5_r1():
    # [R1/normal]
    assert eat(4, 5, 7) == [9, 2]


def test_g6_r1():
    # [R1/normal]
    assert eat(4, 5, 1) == [5, 0]
