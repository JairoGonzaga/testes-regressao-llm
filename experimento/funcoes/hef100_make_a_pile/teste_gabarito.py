"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import make_a_pile


def test_g1_r1():
    # [R1/normal]
    assert make_a_pile(3) == [3, 5, 7]


def test_g2_r1():
    # [R1/normal]
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_g3_r1():
    # [R1/normal]
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_g4_r1():
    # [R1/normal]
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_g5_r1():
    # [R1/normal]
    assert make_a_pile(8) == [8, 10, 12, 14, 16, 18, 20, 22]
