"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import circular_shift


def test_g1_r1():
    # [R1/normal]
    assert circular_shift(100, 2) == '001'


def test_g2_r1():
    # [R1/normal]
    assert circular_shift(12, 1) == '21'


def test_g3_r1():
    # [R1/normal]
    assert circular_shift(12, 2) == '12'


def test_g4_r1():
    # [R1/normal]
    assert circular_shift(97, 8) == '79'


def test_g5_r1():
    # [R1/normal]
    assert circular_shift(11, 101) == '11'
