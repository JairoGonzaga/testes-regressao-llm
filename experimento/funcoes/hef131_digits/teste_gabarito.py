"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import digits


def test_g1_r1():
    # [R1/normal]
    assert digits(5014) == 5


def test_g2_r1():
    # [R1/normal]
    assert digits(98765) == 315


def test_g3_r1():
    # [R1/normal]
    assert digits(5576543) == 2625


def test_g4_r1():
    # [R1/normal]
    assert digits(5) == 5


def test_g5_r1():
    # [R1/normal]
    assert digits(54) == 5


def test_g6_r1():
    # [R1/normal]
    assert digits(120) == 1


def test_g7_r1():
    # [R1/normal]
    assert digits(2468) == 0
