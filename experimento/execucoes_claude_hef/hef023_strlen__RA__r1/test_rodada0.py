import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string dada


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_um_caractere_retorna_um():
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('a b c') == 5
    assert strlen('   ') == 3


def test_r1_string_com_espaco_no_inicio_e_fim():
    assert strlen(' abc ') == 5


def test_r1_string_com_quebra_de_linha_conta_como_caractere():
    assert strlen('ab\ncd') == 5


def test_r1_string_com_tabulacao_conta_como_caractere():
    assert strlen('a\tb') == 3


def test_r1_string_longa_retorna_comprimento_correto():
    assert strlen('x' * 1000) == 1000


def test_r1_string_com_digitos_e_simbolos():
    assert strlen('123!@#') == 6


def test_r1_caracteres_unicode_contam_como_um_cada():
    assert strlen('ção') == 3
    assert strlen('日本語') == 3


def test_r1_emoji_simples_conta_como_um_codepoint():
    assert strlen('😀') == 1


def test_r1_caractere_combinante_conta_como_codepoints_separados():
    # 'e' + combining acute accent (U+0301) = 2 code points
    assert strlen('e\u0301') == 2


def test_r1_string_com_caractere_nulo_conta_o_nulo():
    assert strlen('\x00') == 1
    assert strlen('a\x00b') == 3


def test_r1_resultado_e_inteiro():
    assert isinstance(strlen('abc'), int)
    assert isinstance(strlen(''), int)


def test_r1_strings_iguais_retornam_mesmo_valor():
    assert strlen('hello') == strlen('hello')


# Entradas inválidas: o código atual delega a len(), então não-strings
# levantam TypeError (comportamento fixado para detectar mudanças).


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_entrada_lista_retorna_quantidade_de_elementos():
    # len() aceita qualquer sequência; o código atual não restringe o tipo.
    assert strlen([1, 2, 3]) == 3


def test_r1_entrada_bytes_retorna_quantidade_de_bytes():
    assert strlen(b'abc') == 3
