import pytest
from alvo import median


# R1 — Retorna a mediana dos elementos da lista.
# Exemplos da docstring:
#   median([3, 1, 2, 4, 5]) == 3          (quantidade ímpar: elemento central após ordenar)
#   median([-10, 4, 6, 1000, 10, 20]) == 15.0  (quantidade par: média dos dois centrais)


def test_r1_lista_impar_exemplo_docstring():
    # Exemplo da docstring: 5 elementos, mediana é o central após ordenação (3)
    assert median([3, 1, 2, 4, 5]) == 3


def test_r1_lista_par_exemplo_docstring():
    # Exemplo da docstring: 6 elementos, mediana é a média dos dois centrais (10 e 20)
    assert median([-10, 4, 6, 1000, 10, 20]) == 15.0


def test_r1_lista_com_um_elemento():
    # Caso-limite: um único elemento é sua própria mediana
    assert median([7]) == 7


def test_r1_lista_com_dois_elementos():
    # Caso-limite: menor quantidade par; mediana é a média dos dois valores
    assert median([1, 3]) == 2.0


def test_r1_lista_ja_ordenada_impar():
    # Quantidade ímpar em ordem crescente
    assert median([1, 2, 3, 4, 5]) == 3


def test_r1_lista_ordem_invertida_impar():
    # Quantidade ímpar em ordem decrescente: resultado não depende da ordem de entrada
    assert median([5, 4, 3, 2, 1]) == 3


def test_r1_lista_ja_ordenada_par():
    # Quantidade par em ordem crescente
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_lista_com_elementos_repetidos_impar():
    # Valores repetidos em quantidade ímpar
    assert median([2, 2, 2, 5, 9]) == 2


def test_r1_lista_com_elementos_repetidos_par():
    # Valores repetidos em quantidade par: média dos dois centrais
    assert median([1, 2, 2, 3]) == 2.0


def test_r1_lista_com_negativos():
    # Valores negativos são tratados normalmente
    assert median([-5, -1, -3]) == -3


def test_r1_lista_com_negativos_e_positivos_par():
    # Mistura de sinais em quantidade par
    assert median([-2, -1, 1, 2]) == 0.0


def test_r1_lista_com_floats():
    # Valores não inteiros
    assert median([1.5, 2.5, 3.5]) == 2.5


def test_r1_nao_altera_lista_original():
    # A mediana não deve depender nem modificar a lista de entrada
    entrada = [3, 1, 2]
    median(entrada)
    assert entrada == [3, 1, 2]
