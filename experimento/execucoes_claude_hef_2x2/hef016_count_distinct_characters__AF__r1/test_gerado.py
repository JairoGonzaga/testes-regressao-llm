import pytest

from alvo import count_distinct_characters


# R1 — Contar caracteres distintos, sem diferenciar maiúsculas de minúsculas.

def test_r1_exemplo_docstring_xyzxyz():
    # Exemplo explícito da docstring: 'xyzXYZ' -> 3
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_exemplo_docstring_jerry():
    # Exemplo explícito da docstring: 'Jerry' -> 4 (J, e, r, y)
    assert count_distinct_characters('Jerry') == 4


def test_r1_string_vazia_retorna_zero():
    # Fronteira: sem caracteres, nenhum distinto
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere():
    # Fronteira: um caractere produz contagem 1
    assert count_distinct_characters('a') == 1


def test_r1_caracteres_repetidos_contam_uma_vez():
    # Repetições não aumentam a contagem
    assert count_distinct_characters('aaaa') == 1


def test_r1_todos_caracteres_distintos():
    # Todos diferentes: contagem igual ao tamanho
    assert count_distinct_characters('abcdef') == 6


def test_r1_ignora_caixa_mesma_letra_em_maiusculas_e_minusculas():
    # 'aA' representa a mesma letra sem diferenciar caixa
    assert count_distinct_characters('aA') == 1


def test_r1_ignora_caixa_em_string_toda_maiuscula_ou_minuscula():
    # 'ABC' e 'abc' têm 3 letras distintas independentemente da caixa
    assert count_distinct_characters('ABCabc') == 3


def test_r1_string_somente_maiusculas_com_repeticao():
    # 'AAAA' -> 1 letra distinta
    assert count_distinct_characters('AAAA') == 1


def test_r1_mistura_caixa_com_repeticoes():
    # 'Hello' -> h, e, l, o = 4 distintos (l repetido)
    assert count_distinct_characters('Hello') == 4


def test_r1_espacos_e_simbolos_sao_caracteres():
    # Espaços e símbolos também são caracteres e contam como distintos
    assert count_distinct_characters('a a') == 2


def test_r1_digitos_contam_como_caracteres():
    # Dígitos são caracteres distintos entre si
    assert count_distinct_characters('1122') == 2
