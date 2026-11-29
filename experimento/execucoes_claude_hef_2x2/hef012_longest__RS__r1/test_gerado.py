import pytest
from typing import List, Optional

from alvo import longest


# ---------------------------------------------------------------------------
# R1 — Retorna a string mais longa; em caso de empate, a primeira; None se vazia.
# ---------------------------------------------------------------------------

# Caminho: lista vazia -> `if not strings` verdadeiro -> retorna None
def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_vazia_retorno_e_none_exato_nao_string_vazia():
    resultado = longest([])
    assert resultado is None
    assert resultado != ""


# Caminho: lista não vazia -> `if not strings` falso
def test_r1_lista_com_um_elemento_retorna_esse_elemento():
    assert longest(["a"]) == "a"


def test_r1_exemplo_da_docstring_todas_com_mesmo_tamanho_retorna_primeira():
    # Exemplo da docstring: ['a', 'b', 'c'] -> 'a'
    assert longest(["a", "b", "c"]) == "a"


def test_r1_exemplo_da_docstring_retorna_a_mais_longa():
    # Exemplo da docstring: ['a', 'bb', 'ccc'] -> 'ccc'
    assert longest(["a", "bb", "ccc"]) == "ccc"


def test_r1_mais_longa_no_inicio():
    assert longest(["abc", "a", "ab"]) == "abc"


def test_r1_mais_longa_no_meio():
    assert longest(["a", "abc", "ab"]) == "abc"


def test_r1_mais_longa_no_fim():
    assert longest(["a", "ab", "abc"]) == "abc"


# Empate: a primeira ocorrência de maior comprimento é retornada
def test_r1_empate_retorna_a_primeira_ocorrencia_no_inicio():
    assert longest(["aa", "bb", "c"]) == "aa"


def test_r1_empate_retorna_a_primeira_ocorrencia_no_meio():
    assert longest(["a", "bb", "cc", "d"]) == "bb"


def test_r1_empate_retorna_a_primeira_ocorrencia_no_fim():
    assert longest(["a", "bb", "cc"]) == "bb"


def test_r1_todos_do_mesmo_tamanho_retorna_primeiro():
    assert longest(["xyz", "abc", "def"]) == "xyz"


def test_r1_empate_nao_depende_do_conteudo_lexicografico():
    # "zz" > "aa" lexicograficamente, mas a regra é a primeira ocorrência
    assert longest(["zz", "aa"]) == "zz"
    assert longest(["aa", "zz"]) == "aa"


# Valores-limite de comprimento (0 vs 1 caractere)
def test_r1_string_vazia_isolada_retorna_string_vazia():
    # Lista não vazia com string vazia: não é o caminho None
    assert longest([""]) == ""


def test_r1_string_vazia_com_caracteres_retorna_o_nao_vazio():
    assert longest(["", "a"]) == "a"
    assert longest(["a", ""]) == "a"


def test_r1_multiplas_strings_vazias_retorna_primeira_vazia():
    assert longest(["", ""]) == ""


def test_r1_vazia_depois_de_nao_vazia_nao_substitui():
    assert longest(["abc", "", ""]) == "abc"


# Valores-limite do comprimento máximo: 1 vs 2 caracteres
def test_r1_diferenca_de_um_caractere_escolhe_a_maior():
    assert longest(["a", "ab"]) == "ab"
    assert longest(["ab", "a"]) == "ab"


def test_r1_diferenca_de_um_caractere_no_empate_retorna_primeira():
    assert longest(["ab", "cd"]) == "ab"


# Strings com espaços, símbolos e unicode são contadas por comprimento de caracteres
def test_r1_espacos_contam_como_caracteres():
    assert longest(["a", "a  "]) == "a  "


def test_r1_caracteres_nao_ascii_contam_como_um_caractere():
    # "ação" tem 4 caracteres; "abcde" tem 5
    assert longest(["ação", "abcde"]) == "abcde"
    # "ação" (4) vs "abcd" (4): empate -> primeira
    assert longest(["ação", "abcd"]) == "ação"


def test_r1_strings_com_simbolos_sao_consideradas():
    assert longest(["!!", "##!", "@"]) == "##!"


# Strings repetidas e objetos iguais
def test_r1_strings_identicas_retorna_a_primeira():
    assert longest(["abc", "abc", "abc"]) == "abc"


def test_r1_retorna_string_e_nao_outro_tipo():
    resultado = longest(["abc", "de"])
    assert isinstance(resultado, str)


# Lista muito longa, com a máxima no meio
def test_r1_lista_grande_com_maximo_unico_no_meio():
    entrada = ["x"] * 50 + ["y" * 10] + ["z"] * 50
    assert longest(entrada) == "y" * 10


def test_r1_lista_grande_com_empate_no_fim_retorna_primeira_ocorrencia():
    entrada = ["a"] * 30 + ["bb"] + ["cc"] * 30
    assert longest(entrada) == "bb"


# Entradas que o código não trata explicitamente: comportamento atual
def test_r1_none_na_lista_levanta_type_error():
    # `len(None)` falha; o código atual não filtra None
    with pytest.raises(TypeError):
        longest(["a", None])


def test_r1_inteiros_na_lista_levantam_type_error():
    with pytest.raises(TypeError):
        longest([1, 22, 333])


def test_r1_lista_de_listas_retorna_a_lista_mais_longa():
    # `len` funciona com listas; o código apenas compara comprimentos
    assert longest([[1], [1, 2], [3]]) == [1, 2]


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        longest(None)  # `not None` é True -> retorna None, não levanta
