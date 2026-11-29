"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import add


def test_g1_r1():
    # [R1/normal]
    assert add([4, 5, 6, 7, 2, 122]) == 122


def test_g2_r1():
    # [R1/normal]
    assert add([4, 0, 6, 7]) == 0


def test_g3_r1():
    # [R1/normal]
    assert add([4, 4, 6, 8]) == 12


def test_g4_r1():
    # [R1/normal]
    assert add([4, 88]) == 88
