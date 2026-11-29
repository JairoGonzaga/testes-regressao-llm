"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import right_angle_triangle


def test_g1_r1():
    # [R1/normal]
    assert right_angle_triangle(10, 6, 8) == True


def test_g2_r1():
    # [R1/normal]
    assert right_angle_triangle(3, 4, 5) == True


def test_g3_r1():
    # [R1/normal]
    assert right_angle_triangle(1, 2, 3) == False


def test_g4_r1():
    # [R1/normal]
    assert right_angle_triangle(2, 2, 2) == False


def test_g5_r1():
    # [R1/normal]
    assert right_angle_triangle(7, 24, 25) == True


def test_g6_r1():
    # [R1/normal]
    assert right_angle_triangle(10, 5, 7) == False


def test_g7_r1():
    # [R1/normal]
    assert right_angle_triangle(5, 12, 13) == True


def test_g8_r1():
    # [R1/normal]
    assert right_angle_triangle(15, 8, 17) == True


def test_g9_r1():
    # [R1/normal]
    assert right_angle_triangle(48, 55, 73) == True


def test_g10_r1():
    # [R1/normal]
    assert right_angle_triangle(1, 1, 1) == False


def test_g11_r1():
    # [R1/normal]
    assert right_angle_triangle(2, 2, 10) == False
