"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import string_xor


def test_g1_r1():
    # [R1/normal]
    assert string_xor('111000', '101010') == '010010'


def test_g2_r1():
    # [R1/normal]
    assert string_xor('1', '1') == '0'


def test_g3_r1():
    # [R1/normal]
    assert string_xor('0101', '0000') == '0101'
