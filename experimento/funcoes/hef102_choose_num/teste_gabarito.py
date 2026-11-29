"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import choose_num


def test_g1_r1():
    # [R1/normal]
    assert choose_num(12, 15) == 14


def test_g2_r1():
    # [R1/normal]
    assert choose_num(6, 29) == 28


def test_g3_r1():
    # [R1/normal]
    assert choose_num(13, 12) == -1


def test_g4_r1():
    # [R1/normal]
    assert choose_num(33, 12354) == 12354


def test_g5_r1():
    # [R1/normal]
    assert choose_num(5234, 5233) == -1


def test_g6_r1():
    # [R1/normal]
    assert choose_num(27, 10) == -1


def test_g7_r1():
    # [R1/normal]
    assert choose_num(7, 7) == -1


def test_g8_r1():
    # [R1/normal]
    assert choose_num(546, 546) == 546
