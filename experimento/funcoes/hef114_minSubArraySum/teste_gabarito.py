"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import minSubArraySum


def test_g1_r1():
    # [R1/normal]
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_g2_r1():
    # [R1/normal]
    assert minSubArraySum([-1, -2, -3]) == -6


def test_g3_r1():
    # [R1/normal]
    assert minSubArraySum([-1, -2, -3, 2, -10]) == -14


def test_g4_r1():
    # [R1/normal]
    assert minSubArraySum([-9999999999999999]) == -9999999999999999


def test_g5_r1():
    # [R1/normal]
    assert minSubArraySum([0, 10, 20, 1000000]) == 0


def test_g6_r1():
    # [R1/normal]
    assert minSubArraySum([-1, -2, -3, 10, -5]) == -6


def test_g7_r1():
    # [R1/normal]
    assert minSubArraySum([100, -1, -2, -3, 10, -5]) == -6


def test_g8_r1():
    # [R1/normal]
    assert minSubArraySum([10, 11, 13, 8, 3, 4]) == 3


def test_g9_r1():
    # [R1/normal]
    assert minSubArraySum([100, -33, 32, -1, 0, -2]) == -33


def test_g10_r1():
    # [R1/normal]
    assert minSubArraySum([-10]) == -10


def test_g11_r1():
    # [R1/normal]
    assert minSubArraySum([7]) == 7


def test_g12_r1():
    # [R1/normal]
    assert minSubArraySum([1, -1]) == -1
