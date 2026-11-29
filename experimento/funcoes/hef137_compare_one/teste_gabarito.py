"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import compare_one


def test_g1_r1():
    # [R1/normal]
    assert compare_one('5,1', '6') == '6'


def test_g2_r1():
    # [R1/normal]
    assert compare_one(1, 2) == 2


def test_g3_r1():
    # [R1/normal]
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_g4_r1():
    # [R1/normal]
    assert compare_one(2, 3) == 3


def test_g5_r1():
    # [R1/normal]
    assert compare_one(5, 6) == 6


def test_g6_r1():
    # [R1/normal]
    assert compare_one(1, '2,3') == '2,3'


def test_g7_r1():
    # [R1/normal]
    assert compare_one('1', '2') == '2'


def test_g8_r1():
    # [R1/normal]
    assert compare_one('1', 1) == None
