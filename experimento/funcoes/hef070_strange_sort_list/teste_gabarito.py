"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import strange_sort_list


def test_g1_r1():
    # [R1/normal]
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_g2_r1():
    # [R1/normal]
    assert strange_sort_list([5, 6, 7, 8, 9]) == [5, 9, 6, 8, 7]


def test_g3_r1():
    # [R1/normal]
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_g4_r1():
    # [R1/normal]
    assert strange_sort_list([5, 6, 7, 8, 9, 1]) == [1, 9, 5, 8, 6, 7]


def test_g5_r1():
    # [R1/normal]
    assert strange_sort_list([1, 2, 3, 4, 5, 6, 7, 8]) == [1, 8, 2, 7, 3, 6, 4, 5]


def test_g6_r1():
    # [R1/normal]
    assert strange_sort_list([0, 2, 2, 2, 5, 5, -5, -5]) == [-5, 5, -5, 5, 0, 2, 2, 2]


def test_g7_r1():
    # [R1/normal]
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_g8_r1():
    # [R1/normal]
    assert strange_sort_list([]) == []


def test_g9_r1():
    # [R1/normal]
    assert strange_sort_list([111111]) == [111111]
