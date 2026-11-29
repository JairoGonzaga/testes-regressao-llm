"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import anti_shuffle


def test_g1_r1():
    # [R1/normal]
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_g2_r1():
    # [R1/normal]
    assert anti_shuffle('Hi. My name is Mister Robot. How are you?') == '.Hi My aemn is Meirst .Rboot How aer ?ouy'


def test_g3_r1():
    # [R1/normal]
    assert anti_shuffle('Hi') == 'Hi'


def test_g4_r1():
    # [R1/normal]
    assert anti_shuffle('hello') == 'ehllo'


def test_g5_r1():
    # [R1/normal]
    assert anti_shuffle('number') == 'bemnru'


def test_g6_r1():
    # [R1/normal]
    assert anti_shuffle('abcd') == 'abcd'


def test_g7_r1():
    # [R1/normal]
    assert anti_shuffle('') == ''
