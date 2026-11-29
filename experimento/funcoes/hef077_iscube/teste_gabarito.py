"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import iscube


def test_g1_r1():
    # [R1/normal]
    assert iscube(64) == True


def test_g2_r1():
    # [R1/normal]
    assert iscube(1000) == True


def test_g3_r1():
    # [R1/normal]
    assert iscube(1) == True


def test_g4_r1():
    # [R1/normal]
    assert iscube(2) == False


def test_g5_r1():
    # [R1/normal]
    assert iscube(-1) == True


def test_g6_r1():
    # [R1/normal]
    assert iscube(180) == False


def test_g7_r1():
    # [R1/normal]
    assert iscube(0) == True


def test_g8_r1():
    # [R1/normal]
    assert iscube(1729) == False
