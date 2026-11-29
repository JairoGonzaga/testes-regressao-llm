"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import change_base


def test_g1_r1():
    # [R1/normal]
    assert change_base(8, 3) == '22'


def test_g2_r1():
    # [R1/normal]
    assert change_base(9, 3) == '100'


def test_g3_r1():
    # [R1/normal]
    assert change_base(234, 2) == '11101010'


def test_g4_r1():
    # [R1/normal]
    assert change_base(16, 2) == '10000'


def test_g5_r1():
    # [R1/normal]
    assert change_base(8, 2) == '1000'


def test_g6_r1():
    # [R1/normal]
    assert change_base(7, 2) == '111'


def test_g7_r1():
    # [R1/normal]
    assert change_base(2, 3) == '2'


def test_g8_r1():
    # [R1/normal]
    assert change_base(3, 4) == '3'


def test_g9_r1():
    # [R1/normal]
    assert change_base(4, 5) == '4'


def test_g10_r1():
    # [R1/normal]
    assert change_base(5, 6) == '5'


def test_g11_r1():
    # [R1/normal]
    assert change_base(6, 7) == '6'


def test_g12_r1():
    # [R1/normal]
    assert change_base(7, 8) == '7'
