import pytest
from alvo import words_string


# R1 — Separação de palavras por vírgulas ou espaços (exemplos da docstring)

def test_r1_exemplo_docstring_hi_my_name_is_john():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_one_two_three_four_five_six():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


# R1 — Caminho: entrada vazia (if not s: return [])

def test_r1_string_vazia_retorna_lista_vazia():
    assert words_string("") == []


def test_r1_string_vazia_retorna_lista_nova_a_cada_chamada():
    a = words_string("")
    a.append("x")
    assert words_string("") == []


# R1 — Caminho: entrada somente com separadores (laço sem palavras)

def test_r1_apenas_virgula_retorna_lista_vazia():
    assert words_string(",") == []


def test_r1_apenas_espaco_retorna_lista_vazia():
    assert words_string(" ") == []


def test_r1_apenas_espacos_multiplos_retorna_lista_vazia():
    assert words_string("     ") == []


def test_r1_apenas_virgulas_consecutivas_retorna_lista_vazia():
    assert words_string(",,,") == []


def test_r1_mistura_virgulas_e_espacos_sem_palavras_retorna_lista_vazia():
    assert words_string(", , ,  ,") == []


# R1 — Caminho: letter == ',' (substitui vírgula por espaço)

def test_r1_virgula_unica_separa_duas_palavras():
    assert words_string("a,b") == ["a", "b"]


def test_r1_virgula_seguida_de_espaco_separa_palavras():
    assert words_string("a, b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_no_fim_sao_ignoradas():
    assert words_string(",a,b,") == ["a", "b"]


def test_r1_virgulas_consecutivas_entre_palavras_nao_geram_vazios():
    assert words_string("a,,b") == ["a", "b"]


# R1 — Caminho: letter != ',' (demais caracteres são preservados)

def test_r1_palavra_unica_sem_separador():
    assert words_string("hello") == ["hello"]


def test_r1_espaco_simples_separa_palavras():
    assert words_string("a b") == ["a", "b"]


def test_r1_espacos_multiplos_entre_palavras_nao_geram_vazios():
    assert words_string("a    b") == ["a", "b"]


def test_r1_espaco_no_inicio_e_no_fim_sao_ignorados():
    assert words_string("  a b  ") == ["a", "b"]


def test_r1_tabulacao_e_quebra_de_linha_sao_separadores_de_split():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_r1_caracteres_especiais_sao_preservados_na_palavra():
    assert words_string("a-b.c!") == ["a-b.c!"]


def test_r1_digitos_sao_preservados():
    assert words_string("abc 123, 456") == ["abc", "123", "456"]


def test_r1_unicode_e_preservado():
    assert words_string("café, ação") == ["café", "ação"]


def test_r1_ponto_e_virgula_nao_e_separador():
    assert words_string("a;b") == ["a;b"]


# R1 — Valores-limite de tamanho

def test_r1_um_unico_caractere_nao_separador():
    assert words_string("x") == ["x"]


def test_r1_um_unico_caractere_virgula_retorna_vazio():
    assert words_string(",") == []


def test_r1_um_unico_caractere_espaco_retorna_vazio():
    assert words_string(" ") == []


def test_r1_entrada_longa_com_muitas_palavras():
    entrada = ", ".join(f"p{i}" for i in range(100))
    esperado = [f"p{i}" for i in range(100)]
    assert words_string(entrada) == esperado


# R1 — Entradas inválidas (comportamento atual: None é tratado como vazio)

def test_r1_none_retorna_lista_vazia():
    assert words_string(None) == []


def test_r1_entrada_nao_string_levanta_erro_ao_iterar():
    with pytest.raises(TypeError):
        words_string(123)
