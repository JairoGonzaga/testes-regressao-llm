"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import max_element


def test_g1_r1():
    # [R1/normal]
    assert max_element([1, 2, 3]) == 3


def test_g2_r1():
    # [R1/normal]
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 124, 1, -10]) == 124
