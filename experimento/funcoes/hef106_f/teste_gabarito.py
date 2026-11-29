"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import f


def test_g1_r1():
    # [R1/normal]
    assert f(5) == [1, 2, 6, 24, 15]


def test_g2_r1():
    # [R1/normal]
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_g3_r1():
    # [R1/normal]
    assert f(3) == [1, 2, 6]


def test_g4_r1():
    # [R1/normal]
    assert f(1) == [1]
