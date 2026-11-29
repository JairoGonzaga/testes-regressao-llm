"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import greatest_common_divisor


def test_g1_r1():
    # [R1/normal]
    assert greatest_common_divisor(3, 7) == 1


def test_g2_r1():
    # [R1/normal]
    assert greatest_common_divisor(10, 15) == 5


def test_g3_r1():
    # [R1/normal]
    assert greatest_common_divisor(49, 14) == 7


def test_g4_r1():
    # [R1/normal]
    assert greatest_common_divisor(144, 60) == 12
