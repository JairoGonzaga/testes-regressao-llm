import pytest
from alvo import words_string


# R1 — Separar uma string de palavras por vírgulas ou espaços e retornar a lista de palavras

def test_r1_exemplo_docstring_virgula_e_espaco():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_somente_virgulas_com_espaco():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_r1_separa_somente_por_espacos():
    assert words_string("alpha beta gamma") == ["alpha", "beta", "gamma"]


def test_r1_separa_somente_por_virgulas():
    assert words_string("alpha,beta,gamma") == ["alpha", "beta", "gamma"]


def test_r1_palavra_unica_sem_separadores():
    assert words_string("palavra") == ["palavra"]


def test_r1_preserva_ordem_das_palavras():
    assert words_string("c, b, a") == ["c", "b", "a"]


def test_r1_retorna_lista_de_strings():
    resultado = words_string("um, dois")
    assert isinstance(resultado, list)
    assert all(isinstance(p, str) for p in resultado)


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("a,b", ["a", "b"]),
        ("a, b", ["a", "b"]),
        ("a b", ["a", "b"]),
        ("a , b", ["a", "b"]),
    ],
)
def test_r1_combinacoes_de_separadores(entrada, esperado):
    assert words_string(entrada) == esperado
