"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import common


def test_g1_r1():
    # [R1/normal]
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_g2_r1():
    # [R1/normal]
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_g3_r1():
    # [R1/normal]
    assert common([4, 3, 2, 8], [3, 2, 4]) == [2, 3, 4]


def test_g4_r1():
    # [R1/normal]
    assert common([4, 3, 2, 8], []) == []
