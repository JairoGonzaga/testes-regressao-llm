"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import encode


def test_g1_r1():
    # [R1/normal]
    assert encode('Mudasir') == 'mWDCSKR'


def test_g2_r1():
    # [R1/normal]
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_g3_r1():
    # [R1/normal]
    assert encode('I DoNt KnOw WhAt tO WrItE') == 'k dQnT kNqW wHcT Tq wRkTg'


def test_g4_r1():
    # [R1/normal]
    assert encode('TEST') == 'tgst'


def test_g5_r1():
    # [R1/normal]
    assert encode('YES') == 'ygs'
