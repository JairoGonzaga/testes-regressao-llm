"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_bored


def test_g1_r1():
    # [R1/normal]
    assert is_bored('I love It !') == 1


def test_g2_r1():
    # [R1/normal]
    assert is_bored('I feel good today. I will be productive. will kill It') == 2


def test_g3_r1():
    # [R1/normal]
    assert is_bored('Hello world') == 0


def test_g4_r1():
    # [R1/normal]
    assert is_bored('Is the sky blue?') == 0


def test_g5_r1():
    # [R1/normal]
    assert is_bored('bIt') == 0


def test_g6_r1():
    # [R1/normal]
    assert is_bored('You and I are going for a walk') == 0
