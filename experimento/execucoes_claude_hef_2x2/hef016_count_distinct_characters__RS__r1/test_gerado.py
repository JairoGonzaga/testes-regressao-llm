"""Testes de regressão para count_distinct_characters.

Fixam o comportamento atual: contagem de caracteres distintos ignorando caixa.
"""
import pytest

from alvo import count_distinct_characters


# R1 — Exemplos da docstring

def test_r1_docstring_exemplo_xyzXYZ():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_docstring_exemplo_jerry():
    assert count_distinct_characters('Jerry') == 4


# R1 — Ignora caixa (caminho do .lower())

def test_r1_ignora_caixa_mesma_letra_maiuscula_e_minuscula():
    assert count_distinct_characters('aA') == 1


def test_r1_ignora_caixa_palavra_toda_maiuscula_igual_minuscula():
    assert count_distinct_characters('ABC') == count_distinct_characters('abc') == 3


def test_r1_ignora_caixa_mistura_de_caixas():
    assert count_distinct_characters('AbCaBc') == 3


# R1 — Strings vazia e de um caractere (valores-limite)

def test_r1_string_vazia_retorna_zero():
    assert count_distinct_characters('') == 0


def test_r1_um_caractere_retorna_um():
    assert count_distinct_characters('a') == 1


def test_r1_um_caractere_maiusculo_retorna_um():
    assert count_distinct_characters('Z') == 1


# R1 — Caracteres repetidos (valores-limite do conjunto)

def test_r1_todos_caracteres_repetidos_retorna_um():
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_todos_caracteres_distintos_retorna_comprimento():
    assert count_distinct_characters('abcdef') == 6


def test_r1_repeticao_parcial():
    assert count_distinct_characters('aabbcc') == 3


# R1 — Caracteres não alfabéticos e espaços são contados como quaisquer outros

def test_r1_digitos_contam_como_caracteres():
    assert count_distinct_characters('123123') == 3


def test_r1_espaco_conta_como_caractere_distinto():
    assert count_distinct_characters('a a') == 2


def test_r1_pontuacao_conta_como_caractere_distinto():
    assert count_distinct_characters('a,a.') == 3


def test_r1_caracteres_unicode_nao_ascii():
    assert count_distinct_characters('ÁáÉé') == 2


def test_r1_caracteres_especiais_repetidos():
    assert count_distinct_characters('!!??') == 2


# R1 — Tipo de retorno

def test_r1_retorna_inteiro():
    assert isinstance(count_distinct_characters('Jerry'), int)


# R1 — Entradas inválidas (o código não as trata: espera-se AttributeError/TypeError)

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(['a', 'b'])
