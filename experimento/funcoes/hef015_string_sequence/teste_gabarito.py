"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import string_sequence


def test_g1_r1():
    # [R1/normal]
    assert string_sequence(0) == '0'


def test_g2_r1():
    # [R1/normal]
    assert string_sequence(3) == '0 1 2 3'


def test_g3_r1():
    # [R1/normal]
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'
