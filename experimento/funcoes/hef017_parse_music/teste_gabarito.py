"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import parse_music


def test_g1_r1():
    # [R1/normal]
    assert parse_music('o o o o') == [4, 4, 4, 4]


def test_g2_r1():
    # [R1/normal]
    assert parse_music('o| o| .| .| o o o o') == [2, 2, 1, 1, 4, 4, 4, 4]


def test_g3_r1():
    # [R1/normal]
    assert parse_music('o| .| o| .| o o| o o|') == [2, 1, 2, 1, 4, 2, 4, 2]


def test_g4_r1():
    # [R1/normal]
    assert parse_music('') == []


def test_g5_r1():
    # [R1/normal]
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]
