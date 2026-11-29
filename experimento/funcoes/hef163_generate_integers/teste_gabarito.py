"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import generate_integers


def test_g1_r1():
    # [R1/normal]
    assert generate_integers(2, 10) == [2, 4, 6, 8]


def test_g2_r1():
    # [R1/normal]
    assert generate_integers(10, 2) == [2, 4, 6, 8]


def test_g3_r1():
    # [R1/normal]
    assert generate_integers(132, 2) == [2, 4, 6, 8]


def test_g4_r1():
    # [R1/normal]
    assert generate_integers(17, 89) == []
