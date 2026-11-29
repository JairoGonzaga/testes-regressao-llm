"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import rounded_avg


def test_g1_r1():
    # [R1/normal]
    assert rounded_avg(1, 5) == '0b11'


def test_g2_r1():
    # [R1/normal]
    assert rounded_avg(7, 13) == '0b1010'


def test_g3_r1():
    # [R1/normal]
    assert rounded_avg(964, 977) == '0b1111001010'


def test_g4_r1():
    # [R1/normal]
    assert rounded_avg(996, 997) == '0b1111100100'


def test_g5_r1():
    # [R1/normal]
    assert rounded_avg(560, 851) == '0b1011000010'


def test_g6_r1():
    # [R1/normal]
    assert rounded_avg(185, 546) == '0b101101110'


def test_g7_r1():
    # [R1/normal]
    assert rounded_avg(362, 496) == '0b110101101'


def test_g8_r1():
    # [R1/normal]
    assert rounded_avg(350, 902) == '0b1001110010'


def test_g9_r1():
    # [R1/normal]
    assert rounded_avg(197, 233) == '0b11010111'


def test_g10_r1():
    # [R1/normal]
    assert rounded_avg(5, 5) == '0b101'


def test_g11_r1():
    # [R1/normal]
    assert rounded_avg(7, 5) == -1


def test_g12_r1():
    # [R1/normal]
    assert rounded_avg(5, 1) == -1
