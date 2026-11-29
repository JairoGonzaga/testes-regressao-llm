"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import count_up_to


def test_g1_r1():
    # [R1/normal]
    assert count_up_to(5) == [2, 3]


def test_g2_r1():
    # [R1/normal]
    assert count_up_to(6) == [2, 3, 5]


def test_g3_r1():
    # [R1/normal]
    assert count_up_to(7) == [2, 3, 5]


def test_g4_r1():
    # [R1/normal]
    assert count_up_to(10) == [2, 3, 5, 7]


def test_g5_r1():
    # [R1/normal]
    assert count_up_to(22) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_g6_r1():
    # [R1/normal]
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


def test_g7_r1():
    # [R1/normal]
    assert count_up_to(47) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]


def test_g8_r1():
    # [R1/normal]
    assert count_up_to(101) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def test_g9_r1():
    # [R1/normal]
    assert count_up_to(0) == []


def test_g10_r1():
    # [R1/normal]
    assert count_up_to(1) == []
