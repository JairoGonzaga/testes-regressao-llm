"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import fib4


def test_g1_r1():
    # [R1/normal]
    assert fib4(5) == 4


def test_g2_r1():
    # [R1/normal]
    assert fib4(8) == 28


def test_g3_r1():
    # [R1/normal]
    assert fib4(10) == 104


def test_g4_r1():
    # [R1/normal]
    assert fib4(12) == 386
