"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_palindrome


def test_g1_r1():
    # [R1/normal]
    assert is_palindrome('aba') == True


def test_g2_r1():
    # [R1/normal]
    assert is_palindrome('aaaaa') == True


def test_g3_r1():
    # [R1/normal]
    assert is_palindrome('zbcd') == False


def test_g4_r1():
    # [R1/normal]
    assert is_palindrome('xywyx') == True


def test_g5_r1():
    # [R1/normal]
    assert is_palindrome('xywyz') == False


def test_g6_r1():
    # [R1/normal]
    assert is_palindrome('xywzx') == False


def test_g7_r1():
    # [R1/normal]
    assert is_palindrome('') == True
