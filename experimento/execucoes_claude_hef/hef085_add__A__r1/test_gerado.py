import pytest
from alvo import add


# R1 — Soma dos elementos pares que estão em índices ímpares.

def test_r1_exemplo_da_docstring():
    # Índice 1 contém 2 (par) -> soma 2; índice 3 contém 7 (ímpar) -> ignorado
    assert add([4, 2, 6, 7]) == 2


def test_r1_apenas_um_elemento_no_indice_zero_retorna_zero():
    # Só existe índice 0 (par), que não é ímpar -> nada somado
    assert add([8]) == 0


def test_r1_elemento_par_em_indice_impar_unico():
    # Índice 1 contém 4 (par) -> resultado 4
    assert add([1, 4]) == 4


def test_r1_elemento_impar_em_indice_impar_nao_entra():
    # Índice 1 contém 3 (ímpar) -> resultado 0
    assert add([2, 3]) == 0


def test_r1_todos_pares_em_indices_impares_somados():
    # Índices ímpares: 1, 3, 5 -> valores 2, 4, 6 (todos pares) -> 12
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_r1_pares_em_indices_pares_sao_ignorados():
    # Índices pares (0, 2, 4) contêm pares, mas não devem ser somados
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_r1_mistura_de_pares_e_impares_em_indices_impares():
    # Índices ímpares: 1->3(ímpar), 3->8(par), 5->5(ímpar), 7->10(par) -> 8+10 = 18
    assert add([1, 3, 2, 8, 7, 5, 9, 10]) == 18


def test_r1_numeros_negativos_pares_em_indices_impares():
    # Índice 1 -> -2 (par), índice 3 -> -4 (par) -> soma -6
    assert add([5, -2, 7, -4]) == -6


def test_r1_zero_em_indice_impar_contribui_zero():
    # Zero é par; em índice ímpar soma 0 ao total
    assert add([1, 0, 3, 0]) == 0


def test_r1_lista_com_um_elemento_impar_retorna_zero():
    # Fronteira: lista de tamanho 1, índice 0 não é ímpar
    assert add([7]) == 0


def test_r1_lista_com_dois_elementos_no_limite_de_indice_impar():
    # Fronteira: último índice ímpar em lista de tamanho par
    assert add([9, 6]) == 6
