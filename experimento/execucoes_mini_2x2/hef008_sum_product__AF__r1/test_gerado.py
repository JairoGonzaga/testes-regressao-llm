import pytest
from alvo import sum_product


# R1 — Retorno é uma tupla (soma, produto) de todos os inteiros da lista.

def test_r1_exemplo_da_docstring_lista_vazia():
    # Soma vazia = 0 e produto vazio = 1
    assert sum_product([]) == (0, 1)


def test_r1_exemplo_da_docstring_quatro_inteiros():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_retorno_e_tupla_de_dois_elementos():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_r1_um_unico_elemento_soma_e_produto_sao_o_proprio_valor():
    assert sum_product([7]) == (7, 7)


def test_r1_elemento_zero_zera_o_produto_mas_nao_a_soma():
    assert sum_product([0]) == (0, 0)
    assert sum_product([5, 0, 3]) == (8, 0)


def test_r1_inteiros_negativos_sao_somados_e_multiplicados():
    assert sum_product([-1, -2, -3]) == (-6, -6)
    assert sum_product([-2, 3]) == (1, -6)


def test_r1_produto_de_dois_negativos_e_positivo():
    assert sum_product([-2, -5]) == (-7, 10)


def test_r1_soma_pode_ser_zero_com_elementos_nao_nulos():
    assert sum_product([3, -3]) == (0, -9)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4])


def test_r1_elementos_repetidos_sao_contabilizados():
    assert sum_product([2, 2, 2]) == (6, 8)


def test_r1_lista_com_um_negativo_produto_negativo():
    assert sum_product([-4]) == (-4, -4)


def test_r1_valores_grandes_sem_perda_de_precisao():
    big = 10**6
    assert sum_product([big, big]) == (2 * big, big * big)
