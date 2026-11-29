"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import triangle_area


def test_g1_r1():
    # [R1/normal]
    assert triangle_area(5, 3) == pytest.approx(7.5)


def test_g2_r1():
    # [R1/normal]
    assert triangle_area(2, 2) == pytest.approx(2.0)


def test_g3_r1():
    # [R1/normal]
    assert triangle_area(10, 8) == pytest.approx(40.0)
