"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import fizz_buzz


def test_g1_r1():
    # [R1/normal]
    assert fizz_buzz(78) == 2


def test_g2_r1():
    # [R1/normal]
    assert fizz_buzz(79) == 3


def test_g3_r1():
    # [R1/normal]
    assert fizz_buzz(100) == 3


def test_g4_r1():
    # [R1/normal]
    assert fizz_buzz(200) == 6


def test_g5_r1():
    # [R1/normal]
    assert fizz_buzz(4000) == 192


def test_g6_r1():
    # [R1/normal]
    assert fizz_buzz(10000) == 639


def test_g7_r1():
    # [R1/normal]
    assert fizz_buzz(100000) == 8026


def test_g8_r1():
    # [R1/normal]
    assert fizz_buzz(50) == 0
