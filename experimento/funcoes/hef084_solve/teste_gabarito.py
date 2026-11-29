"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import solve


def test_g1_r1():
    # [R1/normal]
    assert solve(1000) == '1'


def test_g2_r1():
    # [R1/normal]
    assert solve(150) == '110'


def test_g3_r1():
    # [R1/normal]
    assert solve(147) == '1100'


def test_g4_r1():
    # [R1/normal]
    assert solve(333) == '1001'


def test_g5_r1():
    # [R1/normal]
    assert solve(963) == '10010'
