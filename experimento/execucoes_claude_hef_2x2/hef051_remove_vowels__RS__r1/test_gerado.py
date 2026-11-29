import pytest

from alvo import remove_vowels


# R1 — Remove vogais (a, e, i, o, u), maiúsculas e minúsculas, preservando
# os demais caracteres (consoantes, espaços, quebras de linha, símbolos, dígitos).


def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_exemplo_quebra_de_linha_preservada():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_de_palavra():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_somente_vogais_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_vogais_maiusculas_e_minusculas_misturadas():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_permanece_igual():
    assert remove_vowels('zbcd') == 'zbcd'


def test_r1_remove_cada_vogal_individualmente():
    assert remove_vowels('a') == ''
    assert remove_vowels('e') == ''
    assert remove_vowels('i') == ''
    assert remove_vowels('o') == ''
    assert remove_vowels('u') == ''


def test_r1_remove_cada_vogal_maiuscula_individualmente():
    assert remove_vowels('A') == ''
    assert remove_vowels('E') == ''
    assert remove_vowels('I') == ''
    assert remove_vowels('O') == ''
    assert remove_vowels('U') == ''


def test_r1_remove_vogais_em_qualquer_posicao():
    assert remove_vowels('aXe') == 'X'
    assert remove_vowels('Xae') == 'X'
    assert remove_vowels('XaX') == 'XX'


def test_r1_limite_consoante_logo_antes_e_depois_das_vogais_preservada():
    # 'b' (ord 98) e 'f'/'v'/'z' ao redor de vogais não são removidos
    assert remove_vowels('bad') == 'bd'
    assert remove_vowels('vzy') == 'vzy'


def test_r1_letra_y_nao_e_vogal_para_o_codigo():
    assert remove_vowels('y') == 'y'
    assert remove_vowels('Y') == 'Y'
    assert remove_vowels('yay') == 'y'


def test_r1_preserva_espacos_e_tabs():
    assert remove_vowels('a e i o u') == '    '
    assert remove_vowels('\t\tabc\t') == '\t\tbc\t'


def test_r1_preserva_digitos_e_simbolos():
    assert remove_vowels('a1!e2@i3#o4$u5%') == '1!2@3#4$5%'


def test_r1_preserva_caracteres_nao_ascii():
    assert remove_vowels('áéíóú') == 'áéíóú'
    assert remove_vowels('çãb') == 'çãb'


def test_r1_multiplas_quebras_de_linha_preservadas():
    assert remove_vowels('a\n\nb\nc\n') == '\n\nb\nc\n'


def test_r1_somente_quebra_de_linha_permanece():
    assert remove_vowels('\n') == '\n'


def test_r1_string_com_um_caractere_consoante():
    assert remove_vowels('b') == 'b'
    assert remove_vowels('B') == 'B'


def test_r1_vogais_consecutivas_todas_removidas():
    assert remove_vowels('aeiouAEIOU') == ''


def test_r1_palavra_mista_longa():
    assert remove_vowels('Programming In Python') == 'Prgrmmng n Pythn'


def test_r1_entrada_grande_repetida():
    entrada = 'abc' * 1000
    esperado = 'bc' * 1000
    assert remove_vowels(entrada) == esperado


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', ''),
        ('a', ''),
        ('b', 'b'),
        ('AaEeIiOoUu', ''),
        ('hello world', 'hll wrld'),
        ('xyz', 'xyz'),
        ('AEIOUaeiou', ''),
    ],
)
def test_r1_parametrizado_casos_diversos(entrada, esperado):
    assert remove_vowels(entrada) == esperado
