import pytest

from alvo import incr_list


# R1 — Retorna uma nova lista com cada elemento incrementado em 1.

def test_r1_exemplo_docstring_simples():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_docstring_completo():
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia():
    assert incr_list([]) == []


def test_r1_elemento_unico():
    assert incr_list([7]) == [8]


def test_r1_elementos_repetidos():
    assert incr_list([2, 2, 2]) == [3, 3, 3]


def test_r1_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_sao_incrementados():
    assert incr_list([-1, -5, 0]) == [0, -4, 1]


def test_r1_preserva_tamanho_da_lista():
    entrada = [4, 8, 15, 16, 23, 42]
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_preserva_ordem_dos_elementos():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = [1, 2, 3]
    resultado = incr_list(entrada)
    assert resultado == [2, 3, 4]
    assert entrada == [1, 2, 3]
    assert resultado is not entrada
