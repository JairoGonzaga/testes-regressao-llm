"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import fib


def test_g1_r1():
    # [R1/normal]
    assert fib(10) == 55


def test_g2_r1():
    # [R1/normal]
    assert fib(8) == 21


def test_g3_r1():
    # [R1/normal]
    assert fib(11) == 89


def test_g4_r1():
    # [R1/normal]
    assert fib(12) == 144


def test_g5_r1():
    # [R1/normal]
    assert fib(1) == 1
