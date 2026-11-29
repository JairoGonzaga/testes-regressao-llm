"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import even_odd_palindrome


def test_g1_r1():
    # [R1/normal]
    assert even_odd_palindrome(3) == (1, 2)


def test_g2_r1():
    # [R1/normal]
    assert even_odd_palindrome(9) == (4, 5)


def test_g3_r1():
    # [R1/normal]
    assert even_odd_palindrome(1) == (0, 1)


def test_g4_r1():
    # [R1/normal]
    assert even_odd_palindrome(123) == (8, 13)


def test_g5_r1():
    # [R1/normal]
    assert even_odd_palindrome(12) == (4, 6)


def test_g6_r1():
    # [R1/normal]
    assert even_odd_palindrome(63) == (6, 8)


def test_g7_r1():
    # [R1/normal]
    assert even_odd_palindrome(25) == (5, 6)


def test_g8_r1():
    # [R1/normal]
    assert even_odd_palindrome(19) == (4, 6)
