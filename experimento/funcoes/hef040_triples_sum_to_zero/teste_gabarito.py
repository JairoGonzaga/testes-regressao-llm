"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_g1_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_g2_r1():
    # [R1/normal]
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_g3_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_g4_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1, 3, 5, -1]) == False


def test_g5_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_g6_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1, 2, 5, 7]) == False


def test_g7_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1]) == False


def test_g8_r1():
    # [R1/normal]
    assert triples_sum_to_zero([1, 3, 5, -100]) == False


def test_g9_r1():
    # [R1/normal]
    assert triples_sum_to_zero([100, 3, 5, -100]) == False
