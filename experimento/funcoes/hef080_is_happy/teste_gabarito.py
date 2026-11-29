"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_happy


def test_g1_r1():
    # [R1/normal]
    assert is_happy('aabb') == False


def test_g2_r1():
    # [R1/normal]
    assert is_happy('xyy') == False


def test_g3_r1():
    # [R1/normal]
    assert is_happy('iopaxioi') == False


def test_g4_r1():
    # [R1/normal]
    assert is_happy('a') == False


def test_g5_r1():
    # [R1/normal]
    assert is_happy('aa') == False


def test_g6_r1():
    # [R1/normal]
    assert is_happy('abcd') == True


def test_g7_r1():
    # [R1/normal]
    assert is_happy('adb') == True


def test_g8_r1():
    # [R1/normal]
    assert is_happy('iopaxpoi') == True
