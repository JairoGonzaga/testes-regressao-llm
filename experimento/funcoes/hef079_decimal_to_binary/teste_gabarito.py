"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import decimal_to_binary


def test_g1_r1():
    # [R1/normal]
    assert decimal_to_binary(0) == 'db0db'


def test_g2_r1():
    # [R1/normal]
    assert decimal_to_binary(32) == 'db100000db'


def test_g3_r1():
    # [R1/normal]
    assert decimal_to_binary(103) == 'db1100111db'


def test_g4_r1():
    # [R1/normal]
    assert decimal_to_binary(15) == 'db1111db'
