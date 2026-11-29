import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_string_de_um_caractere_retorna_um():
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('   ') == 3
    assert strlen('a b c') == 5


def test_r1_string_com_quebra_de_linha_conta_caractere():
    assert strlen('ab\ncd') == 5


def test_r1_string_com_tabulacao_conta_caractere():
    assert strlen('a\tb') == 3


def test_r1_string_longa_retorna_comprimento_exato():
    texto = 'x' * 1000
    assert strlen(texto) == 1000


def test_r1_string_com_caracteres_unicode_conta_codepoints():
    assert strlen('ção') == 3
    assert strlen('日本語') == 3


def test_r1_string_com_emoji_conta_codepoint():
    assert strlen('😀') == 1


def test_r1_string_com_digitos_e_simbolos():
    assert strlen('123!@#') == 6


def test_r1_retorno_e_inteiro():
    resultado = strlen('hello')
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


def test_r1_string_com_caractere_nulo_conta():
    assert strlen('\x00') == 1
    assert strlen('a\x00b') == 3


def test_r1_comprimento_igual_a_len_nativo():
    for s in ['', 'a', 'abc', 'hello world', 'çã', '\n\t']:
        assert strlen(s) == len(s)


def test_r1_entrada_nao_string_lanca_type_error():
    # O código atual delega a len(); entradas não-sequência lançam TypeError.
    with pytest.raises(TypeError):
        strlen(None)
    with pytest.raises(TypeError):
        strlen(123)


def test_r1_lista_e_aceita_pelo_len_nativo():
    # Comportamento atual: a implementação aceita qualquer objeto com len().
    assert strlen([1, 2, 3]) == 3
    assert strlen(()) == 0
