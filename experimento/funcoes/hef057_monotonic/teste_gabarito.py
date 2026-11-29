"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import monotonic


def test_g1_r1():
    # [R1/normal]
    assert monotonic([1, 2, 4, 10]) == True


def test_g2_r1():
    # [R1/normal]
    assert monotonic([1, 2, 4, 20]) == True


def test_g3_r1():
    # [R1/normal]
    assert monotonic([1, 20, 4, 10]) == False


def test_g4_r1():
    # [R1/normal]
    assert monotonic([4, 1, 0, -10]) == True


def test_g5_r1():
    # [R1/normal]
    assert monotonic([4, 1, 1, 0]) == True


def test_g6_r1():
    # [R1/normal]
    assert monotonic([1, 2, 3, 2, 5, 60]) == False


def test_g7_r1():
    # [R1/normal]
    assert monotonic([1, 2, 3, 4, 5, 60]) == True


def test_g8_r1():
    # [R1/normal]
    assert monotonic([9, 9, 9, 9]) == True
