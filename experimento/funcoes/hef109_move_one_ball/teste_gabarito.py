"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import move_one_ball


def test_g1_r1():
    # [R1/normal]
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_g2_r1():
    # [R1/normal]
    assert move_one_ball([3, 5, 10, 1, 2]) == True


def test_g3_r1():
    # [R1/normal]
    assert move_one_ball([4, 3, 1, 2]) == False


def test_g4_r1():
    # [R1/normal]
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_g5_r1():
    # [R1/normal]
    assert move_one_ball([]) == True
