import pytest

from alvo import smallest_change


# R1 — Número mínimo de alterações para tornar o array palindrômico.
# Uma alteração troca um elemento por qualquer outro valor.


def test_r1_exemplo_da_docstring_quatro_alteracoes():
    # R1: exemplo explícito da docstring
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_da_docstring_uma_alteracao():
    # R1: exemplo explícito da docstring
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_da_docstring_ja_palindromo():
    # R1: exemplo explícito da docstring — já é palindrômico, zero alterações
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_r1_array_vazio_ja_e_palindromo():
    # R1: array vazio é lido igual de trás para frente, portanto 0 alterações
    assert smallest_change([]) == 0


def test_r1_um_elemento_ja_e_palindromo():
    # R1: um único elemento é palindrômico, portanto 0 alterações
    assert smallest_change([7]) == 0


def test_r1_dois_elementos_iguais_ja_e_palindromo():
    # R1: par de elementos iguais já é palindrômico
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_uma_alteracao():
    # R1: basta alterar um dos dois elementos para igualá-los
    assert smallest_change([1, 2]) == 1


def test_r1_palindromo_de_comprimento_par_ja_correto():
    # R1: array de comprimento par já palindrômico
    assert smallest_change([1, 2, 2, 1]) == 0


def test_r1_palindromo_de_comprimento_par_com_uma_divergencia():
    # R1: uma única posição espelhada divergente exige uma alteração
    assert smallest_change([1, 2, 3, 4, 5, 2, 1]) == 1


def test_r1_todos_elementos_iguais_zero_alteracoes():
    # R1: array constante é palindrômico
    assert smallest_change([4, 4, 4, 4, 4]) == 0


def test_r1_todos_elementos_distintos_metade_das_alteracoes():
    # R1: em comprimento 4, pares (1,4) e (2,3) divergem -> 2 alterações
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_comprimento_impar_divergencia_no_centro_nao_conta():
    # R1: o elemento central de um array ímpar não precisa de par,
    # então [1, 2, 9] exige apenas 1 alteração (pares (1,9))
    assert smallest_change([1, 2, 9]) == 1


def test_r1_valores_negativos_e_zero():
    # R1: a regra vale para inteiros em geral, inclusive negativos e zero
    assert smallest_change([-1, 0, 3, 0, -2]) == 1


def test_r1_alteracao_pode_ser_para_qualquer_valor():
    # R1: qualquer elemento pode ser trocado por qualquer outro valor,
    # então cada par divergente custa exatamente uma alteração
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3
