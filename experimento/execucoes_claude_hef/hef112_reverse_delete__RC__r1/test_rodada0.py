import pytest
from alvo import reverse_delete


# ---------------------------------------------------------------------------
# R1 — Remover de s todos os caracteres presentes em c e verificar se o
# resultado é palíndromo. Retorna tupla (resultado, bool).
# ---------------------------------------------------------------------------

# Exemplos da docstring (R1)

def test_r1_exemplo_docstring_abcde_ae_retorna_bcd_false():
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_docstring_abcdef_b_retorna_acdef_false():
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_docstring_abcdedcba_ab_retorna_cdedc_true():
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


# Caminho: resultado vazio (todos os caracteres removidos) -> '' é palíndromo

def test_r1_todos_caracteres_removidos_retorna_vazio_true():
    assert reverse_delete("abc", "abc") == ("", True)


def test_r1_s_vazio_retorna_vazio_true():
    assert reverse_delete("", "abc") == ("", True)


def test_r1_s_vazio_e_c_vazio_retorna_vazio_true():
    assert reverse_delete("", "") == ("", True)


# Caminho: c vazio -> nenhuma remoção; verifica palíndromo de s original

def test_r1_c_vazio_s_palindromo_retorna_true():
    assert reverse_delete("racecar", "") == ("racecar", True)


def test_r1_c_vazio_s_nao_palindromo_retorna_false():
    assert reverse_delete("abc", "") == ("abc", False)


# Caminho: resultado com um único caractere -> palíndromo (limite)

def test_r1_resultado_um_caractere_retorna_true():
    assert reverse_delete("aab", "ab") == ("", True)
    assert reverse_delete("abz", "ab") == ("z", True)


# Caminho: resultado com dois caracteres iguais vs diferentes (limite)

def test_r1_resultado_dois_caracteres_iguais_retorna_true():
    assert reverse_delete("xxa", "a") == ("xx", True)


def test_r1_resultado_dois_caracteres_diferentes_retorna_false():
    assert reverse_delete("xya", "a") == ("xy", False)


# Caminho: resultado com tamanho par palíndromo e ímpar palíndromo

def test_r1_resultado_palindromo_tamanho_par_retorna_true():
    assert reverse_delete("abba", "z") == ("abba", True)


def test_r1_resultado_palindromo_tamanho_impar_retorna_true():
    assert reverse_delete("abcba", "z") == ("abcba", True)


def test_r1_resultado_nao_palindromo_tamanho_par_retorna_false():
    assert reverse_delete("abbc", "z") == ("abbc", False)


def test_r1_resultado_nao_palindromo_tamanho_impar_retorna_false():
    assert reverse_delete("abcd", "z") == ("abcd", False)


# Caminho: sensibilidade a maiúsculas/minúsculas (comparação literal)

def test_r1_remocao_e_case_sensitive_maiuscula_nao_removida():
    # 'A' não está em c = "a", portanto permanece
    assert reverse_delete("Aa", "a") == ("A", True)




# Caminho: c com caracteres repetidos não altera o resultado

def test_r1_c_com_caracteres_repetidos_mesmo_resultado():
    assert reverse_delete("abcde", "aaee") == ("bcd", False)


# Caminho: caracteres de c que não existem em s não alteram o resultado

def test_r1_c_com_caracteres_ausentes_em_s_nao_altera_resultado():
    assert reverse_delete("abcde", "xyz") == ("abcde", False)


# Caminho: s composto apenas de caracteres de c

def test_r1_s_inteiro_de_caracteres_em_c_retorna_vazio_true():
    assert reverse_delete("aaaa", "a") == ("", True)


# Caminho: espaços e caracteres não alfabéticos tratados como caracteres comuns

def test_r1_espaco_em_c_remove_espacos_de_s():
    assert reverse_delete("a b a", " ") == ("aba", True)


def test_r1_caracteres_numericos_e_simbolos():
    assert reverse_delete("1!2!1", "!") == ("121", True)
    assert reverse_delete("1!2!3", "!") == ("123", False)


# Caminho: entradas com unicode

def test_r1_unicode_palindromo_retorna_true():
    assert reverse_delete("ação", "x") == ("ação", False)
    assert reverse_delete("aéa", "z") == ("aéa", True)


# Entradas inválidas: o código não valida tipos; tipos não-string geram erro

def test_r1_s_none_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(None, "a")


def test_r1_c_none_levanta_type_error_quando_s_nao_vazio():
    with pytest.raises(TypeError):
        reverse_delete("abc", None)


def test_r1_s_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(123, "a")


def test_r1_c_inteiro_levanta_type_error_quando_s_nao_vazio():
    with pytest.raises(TypeError):
        reverse_delete("abc", 1)


# Retorno é sempre tupla de (str, bool)

def test_r1_tipo_de_retorno_e_tupla_str_bool():
    resultado = reverse_delete("abcde", "ae")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert isinstance(resultado[0], str)
    assert isinstance(resultado[1], bool)
