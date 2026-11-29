"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_prime


def test_g1_r1():
    # [R1/normal]
    assert is_prime(101) == True


def test_g2_r1():
    # [R1/normal]
    assert is_prime(11) == True


def test_g3_r1():
    # [R1/normal]
    assert is_prime(13441) == True


def test_g4_r1():
    # [R1/normal]
    assert is_prime(61) == True


def test_g5_r1():
    # [R1/normal]
    assert is_prime(1) == False


def test_g6_r1():
    # [R1/normal]
    assert is_prime(5) == True


def test_g7_r1():
    # [R1/normal]
    assert is_prime(17) == True


def test_g8_r1():
    # [R1/normal]
    assert is_prime(6) == False


def test_g9_r1():
    # [R1/normal]
    assert is_prime(4) == False


def test_g10_r1():
    # [R1/normal]
    assert is_prime(85) == False


def test_g11_r1():
    # [R1/normal]
    assert is_prime(77) == False


def test_g12_r1():
    # [R1/normal]
    assert is_prime(255379) == False
