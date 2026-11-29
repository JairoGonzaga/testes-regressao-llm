import pytest
from alvo import reverse_delete


# R1 — Remover de s todos os caracteres presentes em c, e verificar se o
# resultado é palíndromo. Retorna tupla (resultado, bool).


def test_r1_exemplo_abcde_ae_retorna_bcd_false():
    # Exemplo da docstring: remove 'a' e 'e' de "abcde" -> "bcd", não é palíndromo
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_abcdef_b_retorna_acdef_false():
    # Exemplo da docstring: remove 'b' de "abcdef" -> "acdef", não é palíndromo
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_abcdedcba_ab_retorna_cdedc_true():
    # Exemplo da docstring: remove 'a' e 'b' -> "cdedc", é palíndromo
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


def test_r1_retorno_e_tupla_com_string_e_bool():
    resultado = reverse_delete("abcde", "ae")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert isinstance(resultado[0], str)
    assert isinstance(resultado[1], bool)


def test_r1_remove_todas_ocorrencias_do_caractere():
    # Todas as ocorrências de 'a' devem ser removidas, não apenas a primeira
    assert reverse_delete("aabaa", "a") == ("b", True)


def test_r1_c_sem_caracteres_presentes_em_s_mantem_s():
    # Nenhum caractere de c aparece em s: resultado é s inalterado
    assert reverse_delete("abc", "xyz") == ("abc", False)


def test_r1_c_vazio_mantem_s_e_verifica_palindromo():
    # Sem caracteres a remover: resultado é s; "aba" é palíndromo
    assert reverse_delete("aba", "") == ("aba", True)


def test_r1_s_vazio_retorna_string_vazia_e_true():
    # String vazia lê-se igual de trás pra frente
    assert reverse_delete("", "abc") == ("", True)


def test_r1_s_e_c_vazios_retorna_string_vazia_e_true():
    assert reverse_delete("", "") == ("", True)


def test_r1_remover_todos_os_caracteres_resulta_em_vazio_true():
    # Todos os caracteres de s estão em c: resultado vazio, palíndromo
    assert reverse_delete("abc", "abc") == ("", True)


def test_r1_resultado_de_um_caractere_e_palindromo():
    assert reverse_delete("xa", "a") == ("x", True)


def test_r1_resultado_palindromo_de_dois_caracteres_iguais():
    assert reverse_delete("aabb", "b") == ("aa", True)


def test_r1_resultado_nao_palindromo_quando_inverso_difere():
    # "abc" remove 'z' (ausente) -> "abc", invertido "cba", não é palíndromo
    assert reverse_delete("abcz", "z") == ("abc", False)


def test_r1_distingue_maiusculas_de_minusculas():
    # 'A' e 'a' são caracteres distintos: só 'a' é removido
    assert reverse_delete("aAa", "a") == ("A", True)


def test_r1_ordem_dos_caracteres_em_c_nao_importa():
    assert reverse_delete("abcde", "ea") == reverse_delete("abcde", "ae")


def test_r1_caracteres_repetidos_em_c_nao_alteram_resultado():
    assert reverse_delete("abcde", "aaee") == ("bcd", False)


def test_r1_palindromo_com_caracteres_nao_removidos_no_meio():
    # Remove 'x' de "axbxa" -> "aba", palíndromo
    assert reverse_delete("axbxa", "x") == ("aba", True)
