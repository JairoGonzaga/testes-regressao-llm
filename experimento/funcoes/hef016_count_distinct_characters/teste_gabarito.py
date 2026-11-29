"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import count_distinct_characters


def test_g1_r1():
    # [R1/normal]
    assert count_distinct_characters('abcdecadeCADE') == 5


def test_g2_r1():
    # [R1/normal]
    assert count_distinct_characters('aaaaAAAAaaaa') == 1


def test_g3_r1():
    # [R1/normal]
    assert count_distinct_characters('Jerry jERRY JeRRRY') == 5


def test_g4_r1():
    # [R1/normal]
    assert count_distinct_characters('') == 0


def test_g5_r1():
    # [R1/normal]
    assert count_distinct_characters('abcde') == 5
