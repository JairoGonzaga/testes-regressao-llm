"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import car_race_collision


def test_g1_r1():
    # [R1/normal]
    assert car_race_collision(2) == 4


def test_g2_r1():
    # [R1/normal]
    assert car_race_collision(3) == 9


def test_g3_r1():
    # [R1/normal]
    assert car_race_collision(4) == 16


def test_g4_r1():
    # [R1/normal]
    assert car_race_collision(8) == 64


def test_g5_r1():
    # [R1/normal]
    assert car_race_collision(10) == 100
