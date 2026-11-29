"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_g1_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_g2_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('A') == True


def test_g3_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('apple') == False


def test_g4_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('eeeee') == False


def test_g5_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('Pumpkin pie ') == False


def test_g6_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('Pumpkin pie 1') == False


def test_g7_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('') == False


def test_g8_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('eeeee e ') == False


def test_g9_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_g10_r1():
    # [R1/normal]
    assert check_if_last_char_is_a_letter('apple pi e ') == False
