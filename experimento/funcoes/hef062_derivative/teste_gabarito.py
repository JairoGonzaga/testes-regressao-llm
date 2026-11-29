"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import derivative


def test_g1_r1():
    # [R1/normal]
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_g2_r1():
    # [R1/normal]
    assert derivative([1, 2, 3]) == [2, 6]


def test_g3_r1():
    # [R1/normal]
    assert derivative([3, 2, 1]) == [2, 2]


def test_g4_r1():
    # [R1/normal]
    assert derivative([3, 2, 1, 0, 4]) == [2, 2, 0, 16]


def test_g5_r1():
    # [R1/normal]
    assert derivative([1]) == []
