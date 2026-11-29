import pytest
from alvo import f


# R1: o resultado é uma lista de tamanho n; o elemento no índice i (começando em 1)
# é i! se i for par, ou a soma 1+2+...+i se i for ímpar.

def test_r1_exemplo_da_especificacao():
    # Exemplo fornecido: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_retorna_lista():
    assert isinstance(f(3), list)


def test_r1_tamanho_da_lista_igual_a_n():
    for n in [1, 2, 3, 5, 10]:
        assert len(f(n)) == n


def test_r1_indice_1_e_impar_soma_1_a_1():
    # i = 1 (ímpar): soma de 1 até 1 = 1
    assert f(1) == [1]


def test_r1_indice_2_e_par_fatorial_de_2():
    # i = 2 (par): 2! = 2
    assert f(2) == [1, 2]


def test_r1_indice_3_e_impar_soma_ate_3():
    # i = 3 (ímpar): 1+2+3 = 6
    assert f(3)[2] == 6


def test_r1_indice_4_e_par_fatorial_de_4():
    # i = 4 (par): 4! = 24
    assert f(4)[3] == 24


def test_r1_indice_5_e_impar_soma_ate_5():
    # i = 5 (ímpar): 1+2+3+4+5 = 15
    assert f(5)[4] == 15


def test_r1_indice_6_e_par_fatorial_de_6():
    # i = 6 (par): 6! = 720
    assert f(6)[5] == 720


def test_r1_indice_7_e_impar_soma_ate_7():
    # i = 7 (ímpar): 1+...+7 = 28
    assert f(7)[6] == 28


def test_r1_valores_completos_n_6():
    # Verificação de todos os elementos para n = 6
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_r1_fronteira_n_zero_retorna_lista_vazia():
    # n = 0: tamanho 0 => lista vazia
    assert f(0) == []
