import pytest

from alvo import largest_divisor


# R1 — Para um número n, encontrar o maior número que divide n exatamente,
# menor que n. Exemplo da docstring: largest_divisor(15) == 5.


def test_r1_exemplo_da_docstring():
    # Regra R1: exemplo oficial da especificação.
    assert largest_divisor(15) == 5


def test_r1_numero_composto_par():
    # Regra R1: 12 é divisível por 6 (menor que 12, maior divisor próprio).
    assert largest_divisor(12) == 6


def test_r1_potencia_de_dois():
    # Regra R1: maior divisor próprio de 16 é 8.
    assert largest_divisor(16) == 8


def test_r1_produto_de_dois_primos_distintos():
    # Regra R1: 21 = 3 * 7; maior divisor próprio é 7.
    assert largest_divisor(21) == 7


def test_r1_resultado_e_menor_que_n():
    # Regra R1: o resultado deve ser estritamente menor que n.
    for n in [4, 9, 15, 27, 100]:
        assert largest_divisor(n) < n


def test_r1_resultado_divide_n_exatamente():
    # Regra R1: o resultado deve dividir n exatamente (resto zero).
    for n in [4, 9, 15, 27, 100]:
        assert n % largest_divisor(n) == 0


def test_r1_menor_entrada_com_divisor_proprio():
    # Regra R1 (fronteira): para n = 4, o maior divisor próprio é 2.
    assert largest_divisor(4) == 2


def test_r1_numero_primo_pequeno():
    # Regra R1 (fronteira): para n = 3 (primo), o único divisor menor que n
    # que divide n exatamente é 1.
    assert largest_divisor(3) == 1


def test_r1_numero_primo_maior():
    # Regra R1: para primo grande, o maior divisor próprio é 1.
    assert largest_divisor(97) == 1
