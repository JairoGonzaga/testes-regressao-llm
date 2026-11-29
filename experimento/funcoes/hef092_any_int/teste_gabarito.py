"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import any_int


def test_g1_r1():
    # [R1/normal]
    assert any_int(2, 3, 1) == True


def test_g2_r1():
    # [R1/normal]
    assert any_int(2.5, 2, 3) == False


def test_g3_r1():
    # [R1/normal]
    assert any_int(1.5, 5, 3.5) == False


def test_g4_r1():
    # [R1/normal]
    assert any_int(2, 6, 2) == False


def test_g5_r1():
    # [R1/normal]
    assert any_int(4, 2, 2) == True


def test_g6_r1():
    # [R1/normal]
    assert any_int(2.2, 2.2, 2.2) == False


def test_g7_r1():
    # [R1/normal]
    assert any_int(-4, 6, 2) == True


def test_g8_r1():
    # [R1/normal]
    assert any_int(2, 1, 1) == True


def test_g9_r1():
    # [R1/normal]
    assert any_int(3, 4, 7) == True


def test_g10_r1():
    # [R1/normal]
    assert any_int(3.0, 4, 7) == False
