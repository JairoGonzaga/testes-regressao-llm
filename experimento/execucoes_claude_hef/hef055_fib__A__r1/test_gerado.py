import pytest

from alvo import fib


# R1 - Casos da docstring

def test_r1_fib_10_retorna_55():
    assert fib(10) == 55


def test_r1_fib_1_retorna_1():
    assert fib(1) == 1


def test_r1_fib_8_retorna_21():
    assert fib(8) == 21
