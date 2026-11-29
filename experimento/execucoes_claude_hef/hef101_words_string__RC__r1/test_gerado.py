import pytest
from alvo import words_string


# R1 — Separação de palavras por vírgulas ou espaços (exemplos da docstring)

def test_r1_exemplo_docstring_hi_my_name_is_john():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_seis_palavras():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


# Caminho: `if not s:` verdadeiro (string vazia) — retorno []

def test_r1_caminho_if_not_s_string_vazia_retorna_lista_vazia():
    assert words_string("") == []


# Caminho: `if not s:` falso — s não vazia

def test_r1_caminho_if_not_s_string_nao_vazia_nao_retorna_vazio_cedo():
    assert words_string("a") == ["a"]


# Caminho: laço com `letter == ','` verdadeiro — vírgula vira espaço

def test_r1_caminho_virgula_substituida_por_espaco():
    assert words_string("a,b") == ["a", "b"]


def test_r1_caminho_somente_virgula_retorna_lista_vazia():
    assert words_string(",") == []


def test_r1_caminho_virgulas_consecutivas_sao_ignoradas():
    assert words_string("a,,b") == ["a", "b"]


def test_r1_caminho_virgulas_nas_bordas_sao_ignoradas():
    assert words_string(",a,b,") == ["a", "b"]


# Caminho: laço com `letter == ','` falso — caractere copiado como está

def test_r1_caminho_letra_copiada_sem_alteracao():
    assert words_string("abc") == ["abc"]


def test_r1_caminho_ponto_e_virgula_nao_e_separador():
    assert words_string("a;b") == ["a;b"]


def test_r1_caminho_ponto_nao_e_separador():
    assert words_string("a.b") == ["a.b"]


# Caminho: split() separa por espaços, tabs e quebras de linha

def test_r1_espacos_multiplos_sao_tratados_como_um_separador():
    assert words_string("a   b") == ["a", "b"]


def test_r1_espacos_nas_bordas_sao_removidos():
    assert words_string("  a b  ") == ["a", "b"]


def test_r1_somente_espacos_retorna_lista_vazia():
    assert words_string("     ") == []


def test_r1_tab_e_separador():
    assert words_string("a\tb") == ["a", "b"]


def test_r1_quebra_de_linha_e_separador():
    assert words_string("a\nb") == ["a", "b"]


def test_r1_mistura_virgula_e_espaco():
    assert words_string("a, b ,c") == ["a", "b", "c"]


# Limites de entrada: uma única palavra, sem separadores

def test_r1_palavra_unica_sem_separador():
    assert words_string("Hello") == ["Hello"]


def test_r1_um_caractere_nao_separador():
    assert words_string("x") == ["x"]


# Entradas inválidas: None (falsy, tratado pelo `if not s`)

def test_r1_entrada_none_retorna_lista_vazia():
    assert words_string(None) == []


# Entradas inválidas: tipos não-string

def test_r1_entrada_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        words_string(123)




def test_r1_entrada_zero_retorna_lista_vazia():
    # 0 é falsy, então `if not s` retorna [] antes de iterar
    assert words_string(0) == []
