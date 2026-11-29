"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import largest_prime_factor


def test_g1_r1():
    # [R1/normal]
    assert largest_prime_factor(15) == 5


def test_g2_r1():
    # [R1/normal]
    assert largest_prime_factor(27) == 3


def test_g3_r1():
    # [R1/normal]
    assert largest_prime_factor(63) == 7


def test_g4_r1():
    # [R1/normal]
    assert largest_prime_factor(330) == 11


def test_g5_r1():
    # [R1/normal]
    assert largest_prime_factor(13195) == 29
