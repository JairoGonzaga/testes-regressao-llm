import pytest

from alvo import is_prime


# R1 — Retorna True para números primos e False caso contrário (exemplos da docstring)

def test_r1_composto_seis_retorna_false():
    assert is_prime(6) is False


def test_r1_primo_101_retorna_true():
    assert is_prime(101) is True


def test_r1_primo_11_retorna_true():
    assert is_prime(11) is True


def test_r1_primo_grande_13441_retorna_true():
    assert is_prime(13441) is True


def test_r1_primo_61_retorna_true():
    assert is_prime(61) is True


def test_r1_composto_quatro_retorna_false():
    assert is_prime(4) is False


def test_r1_um_nao_e_primo_retorna_false():
    assert is_prime(1) is False


# R1 — Demais casos derivados diretamente da definição de número primo

@pytest.mark.parametrize("n", [2, 3, 5, 7, 13, 97])
def test_r1_primos_pequenos_retornam_true(n):
    assert is_prime(n) is True


@pytest.mark.parametrize("n", [8, 9, 10, 12, 15, 21, 100])
def test_r1_compostos_pequenos_retornam_false(n):
    assert is_prime(n) is False
