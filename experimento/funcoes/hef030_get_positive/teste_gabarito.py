"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import get_positive


def test_g1_r1():
    # [R1/normal]
    assert get_positive([-1, -2, 4, 5, 6]) == [4, 5, 6]


def test_g2_r1():
    # [R1/normal]
    assert get_positive([5, 3, -5, 2, 3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 3, 9, 123, 1]


def test_g3_r1():
    # [R1/normal]
    assert get_positive([-1, -2]) == []


def test_g4_r1():
    # [R1/normal]
    assert get_positive([]) == []
