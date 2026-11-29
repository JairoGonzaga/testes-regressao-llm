"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import even_odd_count


def test_g1_r1():
    # [R1/normal]
    assert even_odd_count(7) == (0, 1)


def test_g2_r1():
    # [R1/normal]
    assert even_odd_count(-78) == (1, 1)


def test_g3_r1():
    # [R1/normal]
    assert even_odd_count(3452) == (2, 2)


def test_g4_r1():
    # [R1/normal]
    assert even_odd_count(346211) == (3, 3)


def test_g5_r1():
    # [R1/normal]
    assert even_odd_count(-345821) == (3, 3)


def test_g6_r1():
    # [R1/normal]
    assert even_odd_count(-45347) == (2, 3)


def test_g7_r1():
    # [R1/normal]
    assert even_odd_count(-2) == (1, 0)


def test_g8_r1():
    # [R1/normal]
    assert even_odd_count(0) == (1, 0)
