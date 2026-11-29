"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import x_or_y


def test_g1_r1():
    # [R1/normal]
    assert x_or_y(7, 34, 12) == 34


def test_g2_r1():
    # [R1/normal]
    assert x_or_y(3, 33, 5212) == 33


def test_g3_r1():
    # [R1/normal]
    assert x_or_y(1259, 3, 52) == 3


def test_g4_r1():
    # [R1/normal]
    assert x_or_y(7919, -1, 12) == -1


def test_g5_r1():
    # [R1/normal]
    assert x_or_y(15, 8, 5) == 5


def test_g6_r1():
    # [R1/normal]
    assert x_or_y(3609, 1245, 583) == 583


def test_g7_r1():
    # [R1/normal]
    assert x_or_y(91, 56, 129) == 129


def test_g8_r1():
    # [R1/normal]
    assert x_or_y(6, 34, 1234) == 1234


def test_g9_r1():
    # [R1/normal]
    assert x_or_y(1, 2, 0) == 0


def test_g10_r1():
    # [R1/normal]
    assert x_or_y(2, 2, 0) == 2
