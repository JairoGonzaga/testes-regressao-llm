"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import prime_fib


def test_g1_r1():
    # [R1/normal]
    assert prime_fib(4) == 13


def test_g2_r1():
    # [R1/normal]
    assert prime_fib(5) == 89


def test_g3_r1():
    # [R1/normal]
    assert prime_fib(6) == 233


def test_g4_r1():
    # [R1/normal]
    assert prime_fib(7) == 1597


def test_g5_r1():
    # [R1/normal]
    assert prime_fib(8) == 28657


def test_g6_r1():
    # [R1/normal]
    assert prime_fib(9) == 514229


def test_g7_r1():
    # [R1/normal]
    assert prime_fib(10) == 433494437


def test_g8_r1():
    # [R1/normal]
    assert prime_fib(1) == 2


def test_g9_r1():
    # [R1/normal]
    assert prime_fib(2) == 3


def test_g10_r1():
    # [R1/normal]
    assert prime_fib(3) == 5
