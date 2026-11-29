"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import flip_case


def test_g1_r1():
    # [R1/normal]
    assert flip_case('Hello!') == 'hELLO!'


def test_g2_r1():
    # [R1/normal]
    assert flip_case('These violent delights have violent ends') == 'tHESE VIOLENT DELIGHTS HAVE VIOLENT ENDS'


def test_g3_r1():
    # [R1/normal]
    assert flip_case('') == ''
