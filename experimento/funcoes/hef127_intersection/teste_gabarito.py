"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import intersection


def test_g1_r1():
    # [R1/normal]
    assert intersection((-1, 1), (0, 4)) == 'NO'


def test_g2_r1():
    # [R1/normal]
    assert intersection((1, 2), (1, 2)) == 'NO'


def test_g3_r1():
    # [R1/normal]
    assert intersection((1, 2), (2, 3)) == 'NO'


def test_g4_r1():
    # [R1/normal]
    assert intersection((-3, -1), (-5, 5)) == 'YES'


def test_g5_r1():
    # [R1/normal]
    assert intersection((-2, 2), (-4, 0)) == 'YES'


def test_g6_r1():
    # [R1/normal]
    assert intersection((-11, 2), (-1, -1)) == 'NO'


def test_g7_r1():
    # [R1/normal]
    assert intersection((1, 2), (3, 5)) == 'NO'


def test_g8_r1():
    # [R1/normal]
    assert intersection((-2, -2), (-3, -2)) == 'NO'
