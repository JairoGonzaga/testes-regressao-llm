"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import skjkasdkd


def test_g1_r1():
    # [R1/normal]
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10


def test_g2_r1():
    # [R1/normal]
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25


def test_g3_r1():
    # [R1/normal]
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13


def test_g4_r1():
    # [R1/normal]
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11


def test_g5_r1():
    # [R1/normal]
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3


def test_g6_r1():
    # [R1/normal]
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_g7_r1():
    # [R1/normal]
    assert skjkasdkd([8191]) == 19


def test_g8_r1():
    # [R1/normal]
    assert skjkasdkd([8191, 123456, 127, 7]) == 19


def test_g9_r1():
    # [R1/normal]
    assert skjkasdkd([127, 97, 8192]) == 10
