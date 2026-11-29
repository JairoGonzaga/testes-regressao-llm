import pytest
from alvo import encrypt


# R1 — Rotação do alfabeto: cada letra desloca 2*2 = 4 posições para frente,
# com wrap-around no alfabeto.

def test_r1_exemplo_hi_retorna_lm():
    # Exemplo da docstring: 'hi' -> 'lm'
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl_retorna_ewhjklnop():
    # Exemplo da docstring: 'asdfghjkl' -> 'ewhjklnop'
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf_retorna_kj():
    # Exemplo da docstring: 'gf' -> 'kj'
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et_retorna_ix():
    # Exemplo da docstring: 'et' -> 'ix'
    assert encrypt('et') == 'ix'


def test_r1_deslocamento_de_quatro_posicoes():
    # Cada letra avança 4 posições: a->e, b->f, c->g
    assert encrypt('abc') == 'efg'


def test_r1_wrap_around_fim_do_alfabeto():
    # Letras finais dão a volta ao início: w->a, x->b, y->c, z->d
    assert encrypt('wxyz') == 'abcd'


def test_r1_limite_superior_z_retorna_d():
    # Valor-limite: 'z' (última letra) desloca 4 posições circularmente
    assert encrypt('z') == 'd'


def test_r1_limite_inferior_a_retorna_e():
    # Valor-limite: 'a' (primeira letra) desloca 4 posições
    assert encrypt('a') == 'e'


def test_r1_string_vazia_retorna_vazia():
    # Valor-limite: entrada vazia produz saída vazia
    assert encrypt('') == ''


def test_r1_preserva_tamanho_da_string():
    # A cifra é uma substituição letra a letra: o comprimento não muda
    entrada = 'hello'
    assert len(encrypt(entrada)) == len(entrada)


def test_r1_resultado_e_string():
    # O retorno deve ser do tipo str
    assert isinstance(encrypt('hi'), str)
