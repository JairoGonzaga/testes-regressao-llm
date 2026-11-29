"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import rolling_max


def test_g1_r1():
    # [R1/normal]
    assert rolling_max([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_g2_r1():
    # [R1/normal]
    assert rolling_max([3, 2, 3, 100, 3]) == [3, 3, 3, 100, 100]


def test_g3_r1():
    # [R1/normal]
    assert rolling_max([]) == []


def test_g4_r1():
    # [R1/normal]
    assert rolling_max([4, 3, 2, 1]) == [4, 4, 4, 4]
