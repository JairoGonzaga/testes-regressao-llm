import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo.

def test_r1_string_vazia_e_palindromo():
    # Caso da docstring: string vazia é palíndromo.
    assert is_palindrome('') is True


def test_r1_palindromo_impar_simples():
    # Caso da docstring: 'aba' é palíndromo.
    assert is_palindrome('aba') is True


def test_r1_todos_caracteres_iguais():
    # Caso da docstring: 'aaaaa' é palíndromo.
    assert is_palindrome('aaaaa') is True


def test_r1_nao_palindromo():
    # Caso da docstring: 'zbcd' não é palíndromo.
    assert is_palindrome('zbcd') is False


def test_r1_caractere_unico_e_palindromo():
    # Valor-limite: uma única letra lê-se igual de trás para frente.
    assert is_palindrome('a') is True


def test_r1_palindromo_par():
    # Valor-limite: comprimento par também pode ser palíndromo.
    assert is_palindrome('abba') is True


def test_r1_par_quase_palindromo_falha():
    # Valor-limite: diferença apenas na última posição invalida o palíndromo.
    assert is_palindrome('abbc') is False


def test_r1_dois_caracteres_diferentes():
    # Valor-limite: dois caracteres distintos não formam palíndromo.
    assert is_palindrome('ab') is False


def test_r1_diferenca_de_caixa_nao_palindromo():
    # Diferença de maiúsculas/minúsculas altera a igualdade dos caracteres.
    assert is_palindrome('Aba') is False
