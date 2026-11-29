"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import split_words


def test_g1_r1():
    # [R1/normal]
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_g2_r1():
    # [R1/normal]
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_g3_r1():
    # [R1/normal]
    assert split_words('Hello world,!') == ['Hello', 'world,!']


def test_g4_r1():
    # [R1/normal]
    assert split_words('Hello,Hello,world !') == ['Hello,Hello,world', '!']


def test_g5_r1():
    # [R1/normal]
    assert split_words('abcdef') == 3


def test_g6_r1():
    # [R1/normal]
    assert split_words('aaabb') == 2


def test_g7_r1():
    # [R1/normal]
    assert split_words('aaaBb') == 1


def test_g8_r1():
    # [R1/normal]
    assert split_words('') == 0
