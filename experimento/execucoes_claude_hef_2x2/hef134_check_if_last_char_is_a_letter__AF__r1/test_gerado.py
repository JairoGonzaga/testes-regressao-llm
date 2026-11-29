import pytest
from alvo import check_if_last_char_is_a_letter


# R1: retorna True se o último caractere for alfabético e não fizer parte de uma palavra
# (palavra = grupo de caracteres separados por espaço); False caso contrário.


def test_r1_ultimo_caractere_letra_isolada_retorna_true():
    # "pi e": 'e' é a última letra e forma uma palavra de um único caractere
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_ultimo_caractere_faz_parte_de_palavra_retorna_false():
    # "pie": 'e' é o último caractere de uma palavra com mais de um caractere
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_espaco_apos_letra_isolada_retorna_false():
    # O último caractere é um espaço, não uma letra
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


def test_r1_unico_caractere_letra_retorna_true():
    # Uma única letra é uma palavra isolada (sem espaços ao redor)
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_unico_caractere_nao_letra_retorna_false():
    # Último caractere não alfabético
    assert check_if_last_char_is_a_letter("1") is False


def test_r1_ultimo_caractere_nao_alfabetico_retorna_false():
    # Último caractere é um dígito, mesmo isolado
    assert check_if_last_char_is_a_letter("apple pi 3") is False


def test_r1_somente_espacos_retorna_false():
    assert check_if_last_char_is_a_letter("   ") is False


def test_r1_letra_isolada_precedida_de_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("x y") is True


def test_r1_letra_colada_a_outra_palavra_com_espaco_antes_retorna_false():
    # "ab c" -> 'c' isolado é True; "abc" -> 'c' faz parte da palavra
    assert check_if_last_char_is_a_letter("abc") is False


def test_r1_letra_isolada_com_pontuacao_antes_retorna_false():
    # Ponto colado à letra: a palavra "e." não é apenas a letra
    assert check_if_last_char_is_a_letter("pi e.") is False
