import pytest
from typing import List

from alvo import concatenate


# R1 — Concatena uma lista de strings em uma única string.

def test_r1_lista_vazia_retorna_string_vazia():
    # R1: concatenate([]) deve retornar ''
    assert concatenate([]) == ''


def test_r1_concatena_tres_strings_simples():
    # R1: concatenate(['a', 'b', 'c']) deve retornar 'abc'
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    # R1 (fronteira): lista unitária concatena para a própria string
    assert concatenate(['xyz']) == 'xyz'


def test_r1_preserva_ordem_dos_elementos():
    # R1: a concatenação respeita a ordem da lista
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'
    assert concatenate(['ef', 'cd', 'ab']) == 'efcdab'


def test_r1_strings_vazias_na_lista_nao_alteram_resultado():
    # R1 (fronteira): elementos vazios contribuem com nada para o resultado
    assert concatenate(['', 'a', '']) == 'a'
    assert concatenate(['', '']) == ''


def test_r1_strings_com_espacos_e_caracteres_especiais_sao_preservadas():
    # R1: a concatenação não altera o conteúdo dos elementos
    assert concatenate(['a b', ' ', 'c\n']) == 'a b c\n'
