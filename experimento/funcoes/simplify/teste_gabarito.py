"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import simplify


def test_g1_r1():
    # [R1/normal]
    assert simplify('1/5', '5/1') == True


def test_g2_r1():
    # [R1/normal]
    assert simplify('1/6', '2/1') == False


def test_g3_r1():
    # [R1/normal]
    assert simplify('5/1', '3/1') == True


def test_g4_r1():
    # [R1/normal]
    assert simplify('7/10', '10/2') == False


def test_g5_r1():
    # [R1/normal]
    assert simplify('7/2', '4/2') == True


def test_g6_r1():
    # [R1/normal]
    assert simplify('11/6', '6/1') == True


def test_g7_r1():
    # [R1/normal]
    assert simplify('2/3', '5/2') == False


def test_g8_r1():
    # [R1/normal]
    assert simplify('5/2', '3/5') == False


def test_g9_r1():
    # [R1/normal]
    assert simplify('1/5', '1/5') == False


def test_g10_r1():
    # [R1/fronteira]
    assert simplify('1/1', '1/1') == True


def test_g11_r1():
    # [R1/normal]
    assert simplify('3/4', '4/3') == True


def test_g12_r1():
    # [R1/normal]
    assert simplify('1/2', '1/2') == False


def test_g13_r1():
    # [R1/normal]
    assert simplify('3/2', '1/3') == False


def test_g14_r1():
    # [R1/normal]
    assert simplify('100/7', '7/50') == True


def test_g15_r1():
    # [R1/normal]
    assert simplify('10/3', '3/5') == True


def test_g16_r2():
    # [R2/normal]
    assert simplify('2/10', '50/10') == True


def test_g17_r2():
    # [R2/normal]
    assert simplify('2/4', '8/4') == True


def test_g18_r2():
    # [R2/normal]
    assert simplify('2/4', '4/2') == True


def test_g19_r2():
    # [R2/normal]
    assert simplify('6/4', '2/3') == True


def test_g20_r2():
    # [R2/normal]
    assert simplify('9/6', '4/3') == True


def test_g21_r2():
    # [R2/normal]
    assert simplify('4/6', '3/4') == False
