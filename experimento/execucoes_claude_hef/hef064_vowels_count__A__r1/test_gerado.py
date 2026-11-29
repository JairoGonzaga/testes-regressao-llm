import pytest

from alvo import vowels_count


# R1 — Contagem de vogais (a, e, i, o, u), case-insensitive;
#       'y' conta como vogal somente quando está no final da palavra.


def test_r1_exemplo_docstring_abcde():
    # Exemplo da docstring: 'a' e 'e' são vogais
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    # Exemplo da docstring: 'A', 'E' maiúsculas e 'Y' final conta como vogal
    assert vowels_count("ACEDY") == 3


def test_r1_vogais_minusculas_cada_uma():
    assert vowels_count("a") == 1
    assert vowels_count("e") == 1
    assert vowels_count("i") == 1
    assert vowels_count("o") == 1
    assert vowels_count("u") == 1


def test_r1_vogais_maiusculas_cada_uma():
    assert vowels_count("A") == 1
    assert vowels_count("E") == 1
    assert vowels_count("I") == 1
    assert vowels_count("O") == 1
    assert vowels_count("U") == 1


def test_r1_todas_as_vogais_em_palavra():
    assert vowels_count("aeiou") == 5


def test_r1_consoantes_apenas_resultam_em_zero():
    assert vowels_count("bcdfg") == 0


def test_r1_y_no_meio_nao_conta():
    # 'y' não está no final, portanto não é vogal
    assert vowels_count("yes") == 1
    assert vowels_count("system") == 0


def test_r1_y_no_final_minusculo_conta():
    # 'y' no final da palavra é vogal
    assert vowels_count("sky") == 1


def test_r1_y_no_final_maiusculo_conta():
    assert vowels_count("SKY") == 1


def test_r1_y_como_unica_letra_conta():
    # 'y' é o último (e único) caractere, portanto é vogal
    assert vowels_count("y") == 1


def test_r1_y_no_final_com_outras_vogais():
    # 'a' conta; 'y' final conta
    assert vowels_count("happy") == 2


def test_r1_palavra_com_y_final_e_y_no_meio():
    # 'y' no meio não conta; 'y' final conta
    assert vowels_count("yellowy") == 3


def test_r1_string_vazia_retorna_zero():
    # Fronteira: entrada vazia não possui vogais
    assert vowels_count("") == 0


def test_r1_resultado_sempre_inteiro_nao_negativo():
    resultado = vowels_count("programacao")
    assert isinstance(resultado, int)
    assert resultado >= 0


def test_r1_mistura_de_maiusculas_e_minusculas():
    assert vowels_count("AbEcI") == 3
