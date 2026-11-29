"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import max_fill


def test_g1_r1():
    # [R1/normal]
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_g2_r1():
    # [R1/normal]
    assert max_fill([[1, 1, 1, 1], [1, 1, 1, 1]], 9) == 2


def test_g3_r1():
    # [R1/normal]
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_g4_r1():
    # [R1/normal]
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_g5_r1():
    # [R1/normal]
    assert max_fill([[1, 1, 1, 1], [1, 1, 1, 1]], 2) == 4
