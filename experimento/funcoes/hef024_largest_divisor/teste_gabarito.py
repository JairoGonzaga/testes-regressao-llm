"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import largest_divisor


def test_g1_r1():
    # [R1/normal]
    assert largest_divisor(3) == 1


def test_g2_r1():
    # [R1/normal]
    assert largest_divisor(7) == 1


def test_g3_r1():
    # [R1/normal]
    assert largest_divisor(10) == 5


def test_g4_r1():
    # [R1/normal]
    assert largest_divisor(100) == 50


def test_g5_r1():
    # [R1/normal]
    assert largest_divisor(49) == 7
