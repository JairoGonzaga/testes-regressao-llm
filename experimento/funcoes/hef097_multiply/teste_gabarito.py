"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import multiply


def test_g1_r1():
    # [R1/normal]
    assert multiply(148, 412) == 16


def test_g2_r1():
    # [R1/normal]
    assert multiply(19, 28) == 72


def test_g3_r1():
    # [R1/normal]
    assert multiply(14, -15) == 20


def test_g4_r1():
    # [R1/normal]
    assert multiply(76, 67) == 42


def test_g5_r1():
    # [R1/normal]
    assert multiply(17, 27) == 49


def test_g6_r1():
    # [R1/normal]
    assert multiply(2020, 1851) == 0


def test_g7_r1():
    # [R1/normal]
    assert multiply(0, 1) == 0


def test_g8_r1():
    # [R1/normal]
    assert multiply(0, 0) == 0
