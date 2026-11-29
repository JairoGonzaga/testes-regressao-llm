"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import by_length


def test_g1_r1():
    # [R1/normal]
    assert by_length([2, 1, 1, 4, 5, 8, 2, 3]) == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_g2_r1():
    # [R1/normal]
    assert by_length([1, -1, 3, 2]) == ['Three', 'Two', 'One']


def test_g3_r1():
    # [R1/normal]
    assert by_length([9, 4, 8]) == ['Nine', 'Eight', 'Four']


def test_g4_r1():
    # [R1/normal]
    assert by_length([]) == []


def test_g5_r1():
    # [R1/normal]
    assert by_length([1, -1, 55]) == ['One']
