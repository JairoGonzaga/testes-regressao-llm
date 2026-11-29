import pytest
from alvo import anti_shuffle


# R1 — Cada palavra (separada por espaço) é substituída por uma nova palavra
# com os caracteres em ordem crescente de valor ASCII; a ordem das palavras e
# os espaços são preservados.


def test_r1_palavra_unica_ja_ordenada_permanece_igual():
    # Exemplo da docstring: 'Hi' já está em ordem ASCII ('H' < 'i')
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_minusculas_sao_ordenadas():
    # Exemplo da docstring: 'hello' -> 'ehllo'
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_frase_com_pontuacao_preserva_ordem_das_palavras_e_espacos():
    # Exemplo da docstring: 'Hello World!!!' -> 'Hello !!!Wdlor'
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordenacao_usa_valor_ascii_maiusculas_antes_de_minusculas():
    # Em ASCII, letras maiúsculas (65-90) vêm antes das minúsculas (97-122)
    assert anti_shuffle('bA') == 'Ab'


def test_r1_ordenacao_por_valor_ascii_com_digitos_e_simbolos():
    # Dígitos ('0'-'9') têm valor ASCII menor que letras
    assert anti_shuffle('ba1') == '1ab'


def test_r1_caracteres_repetidos_sao_mantidos():
    assert anti_shuffle('banana') == 'aaabnn'


def test_r1_espacos_multiplos_sao_preservados():
    # Espaços entre palavras devem ser mantidos como estão
    assert anti_shuffle('hi  there') == 'hi  eehrt'


def test_r1_espaco_no_inicio_e_no_fim_sao_preservados():
    assert anti_shuffle(' hello ') == ' ehllo '


def test_r1_varias_palavras_mantem_ordem_original():
    assert anti_shuffle('cba fed') == 'abc def'


# Valores-limite


def test_r1_string_vazia_retorna_string_vazia():
    assert anti_shuffle('') == ''


def test_r1_apenas_espacos_sao_preservados():
    assert anti_shuffle('   ') == '   '


def test_r1_caractere_unico_permanece_igual():
    assert anti_shuffle('z') == 'z'


def test_r1_palavra_com_dois_caracteres_fora_de_ordem_e_ordenada():
    assert anti_shuffle('ba') == 'ab'
