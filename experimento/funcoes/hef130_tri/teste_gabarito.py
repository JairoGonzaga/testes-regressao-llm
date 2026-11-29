"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import tri


def test_g1_r1():
    # [R1/normal]
    assert tri(3) == [1, 3, 2.0, 8.0]


def test_g2_r1():
    # [R1/normal]
    assert tri(4) == [1, 3, 2.0, 8.0, 3.0]


def test_g3_r1():
    # [R1/normal]
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 15.0]


def test_g4_r1():
    # [R1/normal]
    assert tri(6) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0]


def test_g5_r1():
    # [R1/normal]
    assert tri(7) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0, 24.0]


def test_g6_r1():
    # [R1/normal]
    assert tri(8) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0, 24.0, 5.0]


def test_g7_r1():
    # [R1/normal]
    assert tri(9) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0, 24.0, 5.0, 35.0]


def test_g8_r1():
    # [R1/normal]
    assert tri(20) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0, 24.0, 5.0, 35.0, 6.0, 48.0, 7.0, 63.0, 8.0, 80.0, 9.0, 99.0, 10.0, 120.0, 11.0]


def test_g9_r1():
    # [R1/normal]
    assert tri(0) == [1]


def test_g10_r1():
    # [R1/normal]
    assert tri(1) == [1, 3]
