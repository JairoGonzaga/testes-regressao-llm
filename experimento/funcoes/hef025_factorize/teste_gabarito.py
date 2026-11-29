"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import factorize


def test_g1_r1():
    # [R1/normal]
    assert factorize(2) == [2]


def test_g2_r1():
    # [R1/normal]
    assert factorize(4) == [2, 2]


def test_g3_r1():
    # [R1/normal]
    assert factorize(8) == [2, 2, 2]


def test_g4_r1():
    # [R1/normal]
    assert factorize(57) == [3, 19]


def test_g5_r1():
    # [R1/normal]
    assert factorize(3249) == [3, 3, 19, 19]


def test_g6_r1():
    # [R1/normal]
    assert factorize(185193) == [3, 3, 3, 19, 19, 19]


def test_g7_r1():
    # [R1/normal]
    assert factorize(20577) == [3, 19, 19, 19]


def test_g8_r1():
    # [R1/normal]
    assert factorize(18) == [2, 3, 3]
