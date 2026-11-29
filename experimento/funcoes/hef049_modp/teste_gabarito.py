"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import modp


def test_g1_r1():
    # [R1/normal]
    assert modp(3, 5) == 3


def test_g2_r1():
    # [R1/normal]
    assert modp(1101, 101) == 2


def test_g3_r1():
    # [R1/normal]
    assert modp(0, 101) == 1


def test_g4_r1():
    # [R1/normal]
    assert modp(3, 11) == 8


def test_g5_r1():
    # [R1/normal]
    assert modp(100, 101) == 1


def test_g6_r1():
    # [R1/normal]
    assert modp(30, 5) == 4


def test_g7_r1():
    # [R1/normal]
    assert modp(31, 5) == 3
