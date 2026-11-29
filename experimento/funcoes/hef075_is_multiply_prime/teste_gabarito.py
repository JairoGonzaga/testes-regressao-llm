"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_multiply_prime


def test_g1_r1():
    # [R1/normal]
    assert is_multiply_prime(5) == False


def test_g2_r1():
    # [R1/normal]
    assert is_multiply_prime(30) == True


def test_g3_r1():
    # [R1/normal]
    assert is_multiply_prime(8) == True


def test_g4_r1():
    # [R1/normal]
    assert is_multiply_prime(10) == False


def test_g5_r1():
    # [R1/normal]
    assert is_multiply_prime(125) == True


def test_g6_r1():
    # [R1/normal]
    assert is_multiply_prime(105) == True


def test_g7_r1():
    # [R1/normal]
    assert is_multiply_prime(126) == False


def test_g8_r1():
    # [R1/normal]
    assert is_multiply_prime(729) == False


def test_g9_r1():
    # [R1/normal]
    assert is_multiply_prime(891) == False


def test_g10_r1():
    # [R1/normal]
    assert is_multiply_prime(1001) == True
