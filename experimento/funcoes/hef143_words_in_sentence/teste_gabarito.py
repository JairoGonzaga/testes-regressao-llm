"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import words_in_sentence


def test_g1_r1():
    # [R1/normal]
    assert words_in_sentence('This is a test') == 'is'


def test_g2_r1():
    # [R1/normal]
    assert words_in_sentence('Hi I am Hussein') == 'Hi am Hussein'


def test_g3_r1():
    # [R1/normal]
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_g4_r1():
    # [R1/normal]
    assert words_in_sentence('there is no place available here') == 'there is no place'


def test_g5_r1():
    # [R1/normal]
    assert words_in_sentence('go for it') == 'go for it'


def test_g6_r1():
    # [R1/normal]
    assert words_in_sentence('here') == ''


def test_g7_r1():
    # [R1/normal]
    assert words_in_sentence('here is') == 'is'
