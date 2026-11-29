"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import special_factorial


def test_g1_r1():
    # [R1/normal]
    assert special_factorial(4) == 288


def test_g2_r1():
    # [R1/normal]
    assert special_factorial(5) == 34560


def test_g3_r1():
    # [R1/normal]
    assert special_factorial(7) == 125411328000


def test_g4_r1():
    # [R1/normal]
    assert special_factorial(1) == 1
