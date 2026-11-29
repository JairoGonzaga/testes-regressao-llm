"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import mean_absolute_deviation


def test_g1_r1():
    # [R1/normal]
    assert mean_absolute_deviation([1.0, 2.0, 3.0]) == pytest.approx(0.6666666666666666)


def test_g2_r1():
    # [R1/normal]
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_g3_r1():
    # [R1/normal]
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)
