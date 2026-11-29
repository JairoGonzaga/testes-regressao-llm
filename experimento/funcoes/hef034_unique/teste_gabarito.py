"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import unique


def test_g1_r1():
    # [R1/normal]
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]
