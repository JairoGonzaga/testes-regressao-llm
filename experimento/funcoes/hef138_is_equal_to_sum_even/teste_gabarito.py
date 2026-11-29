"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_equal_to_sum_even


def test_g1_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(10) == True


def test_g2_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(12) == True


def test_g3_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(16) == True


def test_g4_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(4) == False


def test_g5_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(6) == False


def test_g6_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(8) == True


def test_g7_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(11) == False


def test_g8_r1():
    # [R1/normal]
    assert is_equal_to_sum_even(13) == False
