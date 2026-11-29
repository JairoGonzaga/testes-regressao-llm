"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import truncate_number


def test_g1_r1():
    # [R1/normal]
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_g2_r1():
    # [R1/normal]
    assert truncate_number(1.33) == pytest.approx(0.33000000000000007)


def test_g3_r1():
    # [R1/normal]
    assert truncate_number(123.456) == pytest.approx(0.45600000000000307)
