"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import vowels_count


def test_g1_r1():
    # [R1/normal]
    assert vowels_count('bye') == 1


def test_g2_r1():
    # [R1/normal]
    assert vowels_count('bYe') == 1


def test_g3_r1():
    # [R1/normal]
    assert vowels_count('abcde') == 2


def test_g4_r1():
    # [R1/normal]
    assert vowels_count('Alone') == 3


def test_g5_r1():
    # [R1/normal]
    assert vowels_count('key') == 2


def test_g6_r1():
    # [R1/normal]
    assert vowels_count('keY') == 2


def test_g7_r1():
    # [R1/normal]
    assert vowels_count('ACEDY') == 3
