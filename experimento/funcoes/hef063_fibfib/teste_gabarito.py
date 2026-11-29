"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import fibfib


def test_g1_r1():
    # [R1/normal]
    assert fibfib(2) == 1


def test_g2_r1():
    # [R1/normal]
    assert fibfib(1) == 0


def test_g3_r1():
    # [R1/normal]
    assert fibfib(5) == 4


def test_g4_r1():
    # [R1/normal]
    assert fibfib(8) == 24


def test_g5_r1():
    # [R1/normal]
    assert fibfib(10) == 81


def test_g6_r1():
    # [R1/normal]
    assert fibfib(12) == 274


def test_g7_r1():
    # [R1/normal]
    assert fibfib(14) == 927
