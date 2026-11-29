"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import digitSum


def test_g1_r1():
    # [R1/normal]
    assert digitSum('abAB') == 131


def test_g2_r1():
    # [R1/normal]
    assert digitSum('abcCd') == 67


def test_g3_r1():
    # [R1/normal]
    assert digitSum('helloE') == 69


def test_g4_r1():
    # [R1/normal]
    assert digitSum('woArBld') == 131


def test_g5_r1():
    # [R1/normal]
    assert digitSum('aAaaaXa') == 153


def test_g6_r1():
    # [R1/normal]
    assert digitSum(' How are yOu?') == 151


def test_g7_r1():
    # [R1/normal]
    assert digitSum('You arE Very Smart') == 327


def test_g8_r1():
    # [R1/normal]
    assert digitSum('') == 0
