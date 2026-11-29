"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import specialFilter


def test_g1_r1():
    # [R1/normal]
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_g2_r1():
    # [R1/normal]
    assert specialFilter([71, -2, -33, 75, 21, 19]) == 3


def test_g3_r1():
    # [R1/normal]
    assert specialFilter([5, -2, 1, -5]) == 0


def test_g4_r1():
    # [R1/normal]
    assert specialFilter([15, -73, 14, -15]) == 1


def test_g5_r1():
    # [R1/normal]
    assert specialFilter([43, -12, 93, 125, 121, 109]) == 4


def test_g6_r1():
    # [R1/normal]
    assert specialFilter([1]) == 0


def test_g7_r1():
    # [R1/normal]
    assert specialFilter([]) == 0
