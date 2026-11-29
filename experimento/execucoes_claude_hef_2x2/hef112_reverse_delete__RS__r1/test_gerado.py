import pytest
from alvo import reverse_delete


# R1 — Remove de s todos os caracteres presentes em c e retorna (resultado, é_palindromo)


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_abcde_ae():
    assert reverse_delete("abcde", "ae") == ('bcd', False)


def test_r1_exemplo_docstring_abcdef_b():
    assert reverse_delete("abcdef", "b") == ('acdef', False)


def test_r1_exemplo_docstring_abcdedcba_ab():
    assert reverse_delete("abcdedcba", "ab") == ('cdedc', True)


# --- Caminho: remoção de caracteres (filtro não vazio) ---

def test_r1_remove_todas_as_ocorrencias_do_caractere():
    assert reverse_delete("banana", "a") == ('bnn', True)


def test_r1_remove_multiplas_ocorrencias_de_varios_caracteres():
    assert reverse_delete("aabbccaabb", "ab") == ('cc', True)


def test_r1_nao_remove_caractere_ausente_em_c():
    assert reverse_delete("xyz", "a") == ('xyz', False)


def test_r1_c_vazio_mantem_s_inteiro():
    assert reverse_delete("abcba", "") == ('abcba', True)


def test_r1_c_vazio_mantem_s_nao_palindromo():
    assert reverse_delete("abc", "") == ('abc', False)


# --- Valores-limite ---

def test_r1_s_vazio_retorna_string_vazia_palindromo():
    assert reverse_delete("", "abc") == ('', True)


def test_r1_s_vazio_e_c_vazio():
    assert reverse_delete("", "") == ('', True)


def test_r1_remove_tudo_resulta_em_vazio_palindromo():
    assert reverse_delete("abc", "abc") == ('', True)


def test_r1_remove_tudo_com_c_maior_que_s():
    assert reverse_delete("aa", "aaaaa") == ('', True)


def test_r1_um_caractere_nao_removido_e_palindromo():
    assert reverse_delete("a", "b") == ('a', True)


def test_r1_um_caractere_removido_resulta_vazio():
    assert reverse_delete("a", "a") == ('', True)


def test_r1_dois_caracteres_iguais_palindromo():
    assert reverse_delete("aa", "b") == ('aa', True)


def test_r1_dois_caracteres_diferentes_nao_palindromo():
    assert reverse_delete("ab", "c") == ('ab', False)


def test_r1_resultado_palindromo_de_comprimento_impar():
    assert reverse_delete("abxba", "x") == ('aba', True)


def test_r1_resultado_nao_palindromo_de_comprimento_par():
    assert reverse_delete("abcd", "") == ('abcd', False)


# --- Sensibilidade a maiúsculas/minúsculas e caracteres especiais ---

def test_r1_comparacao_e_sensivel_a_maiusculas():
    assert reverse_delete("Aa", "a") == ('A', True)


def test_r1_nao_remove_maiuscula_quando_c_tem_minuscula():
    assert reverse_delete("ABC", "abc") == ('ABC', False)


def test_r1_remove_espacos_quando_em_c():
    assert reverse_delete("a b a", " ") == ('aba', True)


def test_r1_remove_digitos():
    assert reverse_delete("a1b2a", "12") == ('aba', True)


def test_r1_caracteres_unicode_palindromo():
    assert reverse_delete("áéá", "x") == ('áéá', True)


def test_r1_caracteres_unicode_removidos():
    assert reverse_delete("áéí", "é") == ('áí', False)


# --- Entradas inválidas (comportamento atual: propaga exceção do Python) ---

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
