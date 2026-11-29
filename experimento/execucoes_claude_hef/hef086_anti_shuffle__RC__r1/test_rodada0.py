import pytest
from alvo import anti_shuffle


# ---------------------------------------------------------------------------
# R1 — Ordena os caracteres de cada palavra (separada por espaço) por valor
#      ASCII crescente, mantendo a ordem das palavras e dos espaços.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_palavra_unica_ja_ordenada():
    # Exemplo da docstring: 'Hi' já está em ordem ASCII ('H' < 'i')
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_exemplo_docstring_palavra_unica_ordena_caracteres():
    # Exemplo da docstring: 'hello' -> 'ehllo'
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_exemplo_docstring_frase_com_pontuacao():
    # Exemplo da docstring: pontuação é ordenada junto com as letras
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordenacao_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97): maiúsculas vêm antes de minúsculas
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordenacao_ascii_digitos_antes_de_letras():
    # '0'(48) < '9'(57) < 'A'(65) < 'a'(97)
    assert anti_shuffle('a9A0') == '09Aa'


def test_r1_palavra_com_um_caractere_inalterada():
    assert anti_shuffle('x') == 'x'


def test_r1_palavra_ja_ordenada_inalterada():
    assert anti_shuffle('abc') == 'abc'


def test_r1_palavra_ordem_inversa_e_totalmente_ordenada():
    assert anti_shuffle('cba') == 'abc'


def test_r1_caracteres_repetidos_sao_agrupados_ordenadamente():
    assert anti_shuffle('banana') == 'aaabnn'


# ---------------------------------------------------------------------------
# R1 (cont.) — Preservação da ordem das palavras e dos espaços
# ---------------------------------------------------------------------------



def test_r1_preserva_quantidade_de_espacos_simples_entre_palavras():
    assert anti_shuffle('ba dc fe') == 'ab cd ef'


def test_r1_preserva_espacos_duplos_entre_palavras():
    # split(' ') gera palavras vazias; juntar com ' ' preserva os espaços extras
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_r1_preserva_espaco_inicial():
    assert anti_shuffle(' ba') == ' ab'


def test_r1_preserva_espaco_final():
    assert anti_shuffle('ba ') == 'ab '


def test_r1_preserva_multiplos_espacos_inicial_e_final():
    assert anti_shuffle('  ba  ') == '  ab  '


# ---------------------------------------------------------------------------
# R1 (cont.) — Entradas limite e vazias
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert anti_shuffle('') == ''


def test_r1_apenas_um_espaco_retorna_um_espaco():
    assert anti_shuffle(' ') == ' '


def test_r1_apenas_espacos_multiplos_sao_preservados():
    assert anti_shuffle('   ') == '   '


def test_r1_palavra_vazia_entre_espacos_preservada():
    # Caso limite: separador consecutivo gera elemento vazio no split
    assert anti_shuffle('a  b') == 'a  b'


# ---------------------------------------------------------------------------
# R1 (cont.) — Caracteres não ASCII / não letras
# ---------------------------------------------------------------------------

def test_r1_tabulacao_nao_e_separador_e_e_ordenada_na_palavra():
    # Apenas ' ' separa palavras; '\t' (9) é ordenado junto com a palavra
    assert anti_shuffle('b\ta') == '\tab'


def test_r1_quebra_de_linha_nao_e_separador_e_e_ordenada():
    # '\n' (10) é ordenado como qualquer caractere
    assert anti_shuffle('b\na') == '\nab'


def test_r1_caractere_nao_ascii_ordenado_por_codepoint():
    # 'á' (U+00E1) > 'z' (U+007A): ordenação por código Unicode
    assert anti_shuffle('áz') == 'zá'


