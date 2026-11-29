"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import prime_length


def test_g1_r1():
    # [R1/normal]
    assert prime_length('gogo') == False


def test_g2_r1():
    # [R1/normal]
    assert prime_length('Hello') == True


def test_g3_r1():
    # [R1/normal]
    assert prime_length('abcdcba') == True


def test_g4_r1():
    # [R1/normal]
    assert prime_length('kittens') == True


def test_g5_r1():
    # [R1/normal]
    assert prime_length('orange') == False


def test_g6_r1():
    # [R1/normal]
    assert prime_length('wow') == True


def test_g7_r1():
    # [R1/normal]
    assert prime_length('world') == True


def test_g8_r1():
    # [R1/normal]
    assert prime_length('MadaM') == True


def test_g9_r1():
    # [R1/normal]
    assert prime_length('Wow') == True


def test_g10_r1():
    # [R1/normal]
    assert prime_length('') == False


def test_g11_r1():
    # [R1/normal]
    assert prime_length('HI') == True


def test_g12_r1():
    # [R1/normal]
    assert prime_length('go') == True


def test_g13_r1():
    # [R1/normal]
    assert prime_length('aaaaaaaaaaaaaaa') == False


def test_g14_r1():
    # [R1/normal]
    assert prime_length('Madam') == True


def test_g15_r1():
    # [R1/normal]
    assert prime_length('M') == False


def test_g16_r1():
    # [R1/normal]
    assert prime_length('0') == False
