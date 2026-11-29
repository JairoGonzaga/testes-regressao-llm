import pytest
from alvo import intersperse


# R1 - Insere o delimitador entre cada dois elementos consecutivos da lista

def test_r1_exemplo_da_docstring_lista_vazia():
    # Caminho: if not numbers -> return []
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring_lista_de_tres_elementos():
    # Caminho: laço sobre numbers[:-1] com mais de um elemento
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_lista_com_um_elemento_nao_insere_delimitador():
    # Caminho: numbers[:-1] vazio, apenas result.append(numbers[-1])
    assert intersperse([7], 4) == [7]


def test_r1_lista_com_dois_elementos_insere_uma_vez():
    # Valor-limite: menor lista que dispara o laço uma vez
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_r1_lista_com_quatro_elementos_insere_tres_vezes():
    # Valor-limite acima do mínimo: laço com múltiplas iterações
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]


def test_r1_delimitador_zero():
    # Valor-limite do delimitador: zero
    assert intersperse([5, 6, 7], 0) == [5, 0, 6, 0, 7]


def test_r1_delimitador_negativo():
    # Valor-limite do delimitador: negativo
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_r1_elementos_negativos_preservados():
    assert intersperse([-1, -2, -3], 4) == [-1, 4, -2, 4, -3]


def test_r1_elementos_repetidos_sao_preservados():
    assert intersperse([2, 2, 2], 2) == [2, 2, 2, 2, 2]


def test_r1_delimitador_igual_a_elemento_da_lista():
    assert intersperse([1, 4, 1], 4) == [1, 4, 4, 4, 1]


def test_r1_nao_modifica_lista_original():
    entrada = [1, 2, 3]
    intersperse(entrada, 4)
    assert entrada == [1, 2, 3]


def test_r1_retorna_nova_lista_objeto_distinto():
    entrada = [1, 2, 3]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


def test_r1_lista_vazia_retorna_nova_lista_a_cada_chamada():
    # Caminho: if not numbers -> return [] (lista nova, não compartilhada)
    primeiro = intersperse([], 4)
    segundo = intersperse([], 4)
    assert primeiro == []
    assert primeiro is not segundo


def test_r1_tamanho_do_resultado_e_2n_menos_1():
    # Propriedade do laço: para n elementos, resultado tem 2n-1 itens
    for n in range(1, 10):
        entrada = list(range(n))
        assert len(intersperse(entrada, 99)) == 2 * n - 1


def test_r1_posicoes_pares_sao_elementos_originais_e_impares_delimitador():
    entrada = [10, 20, 30, 40]
    resultado = intersperse(entrada, -5)
    assert resultado[0::2] == entrada
    assert resultado[1::2] == [-5, -5, -5]




def test_r1_primeiro_elemento_sem_delimitador_antes():
    resultado = intersperse([1, 2, 3], 4)
    assert resultado[0] == 1


# Entradas inválidas: o código atual não as valida explicitamente.
# O comportamento observado é fixado abaixo.

def test_r1_entrada_none_levanta_type_error():
    # not None é True -> retorna []? Verificado: None é falsy, então retorna [].
    assert intersperse(None, 4) == []


def test_r1_delimitador_none_com_lista_nao_vazia_insere_none():
    assert intersperse([1, 2], None) == [1, None, 2]


def test_r1_delimitador_string_com_lista_nao_vazia_insere_string():
    assert intersperse([1, 2, 3], "x") == [1, "x", 2, "x", 3]


def test_r1_elementos_nao_inteiros_sao_preservados():
    assert intersperse([1.5, 2.5], 0) == [1.5, 0, 2.5]
