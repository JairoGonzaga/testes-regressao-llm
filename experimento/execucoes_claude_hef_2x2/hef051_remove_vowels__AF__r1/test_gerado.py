import pytest

from alvo import remove_vowels


# R1 — remove_vowels recebe uma string e retorna a string sem vogais.

def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_remove_vogais_preservando_quebra_de_linha():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_de_palavra_simples():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_apenas_com_vogais_retorna_string_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_remove_vogais_maiusculas_e_minusculas():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_permanece_inalterada():
    assert remove_vowels('zbcd') == 'zbcd'
