import pytest

from alvo import fizz_buzz


# R1 — Conta quantas vezes o dígito 7 aparece nos inteiros menores que n
# que são divisíveis por 11 ou 13.


def test_r1_exemplo_docstring_50_retorna_zero():
    # Exemplo da docstring: nenhum múltiplo de 11 ou 13 abaixo de 50 contém o dígito 7
    assert fizz_buzz(50) == 0


def test_r1_exemplo_docstring_78_retorna_dois():
    # Exemplo da docstring: 77 (múltiplo de 11) e 70 (múltiplo de 7? não; 70 não é múltiplo de 11/13)
    # Os candidatos válidos são 7 não-múltiplo; 77 = 7*11 contém dois 7s -> conta 2
    assert fizz_buzz(78) == 2


def test_r1_exemplo_docstring_79_retorna_tres():
    # Exemplo da docstring: ao incluir 78 (múltiplo de 13, contém um 7), o total sobe para 3
    assert fizz_buzz(79) == 3


def test_r1_n_zero_retorna_zero():
    # Não há inteiros positivos menores que 0 para analisar
    assert fizz_buzz(0) == 0


def test_r1_n_um_retorna_zero():
    # Só o 0 é menor que 1; 0 é divisível por 11 e 13, mas não contém o dígito 7
    assert fizz_buzz(1) == 0


def test_r1_limite_inferior_nao_inclui_n():
    # Números estritamente menores que n: para n = 7, o 7 não entra na contagem
    assert fizz_buzz(7) == 0


def test_r1_n_negativo_retorna_zero():
    # Não há inteiros não negativos menores que um valor negativo
    assert fizz_buzz(-10) == 0


def test_r1_limite_inclui_numero_imediatamente_abaixo_de_n():
    # 78 é menor que 79 e divisível por 13, contendo um 7 -> a contagem deve incluí-lo
    assert fizz_buzz(79) - fizz_buzz(78) == 1
