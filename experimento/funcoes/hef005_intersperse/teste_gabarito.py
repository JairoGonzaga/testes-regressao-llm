"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import intersperse


def test_g1_r1():
    # [R1/normal]
    assert intersperse([5, 6, 3, 2], 8) == [5, 8, 6, 8, 3, 8, 2]


def test_g2_r1():
    # [R1/normal]
    assert intersperse([2, 2, 2], 2) == [2, 2, 2, 2, 2]


def test_g3_r1():
    # [R1/normal]
    assert intersperse([], 7) == []
