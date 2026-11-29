import pytest

from alvo import sort_even


# R1 — Índices ímpares permanecem idênticos; índices pares são ordenados entre si.


def test_r1_docstring_exemplo_1():
    # Exemplo da docstring: lista de tamanho ímpar
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2():
    # Exemplo da docstring: lista de tamanho par, pares desordenados
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_lista_vazia():
    # Caminho: laço não executa, evens vazio, sem append final
    assert sort_even([]) == []


def test_r1_um_elemento():
    # Caminho: evens tem 1 elemento, odds vazio -> entra no if final
    assert sort_even([7]) == [7]


def test_r1_dois_elementos_ordenados():
    # Caminho: evens e odds com mesmo tamanho, sem append final
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_invertidos_nao_mexe_no_impar():
    # Índice ímpar (2) não deve ser alterado
    assert sort_even([2, 1]) == [1, 2]


def test_r1_par_com_impares_fixos():
    # Valores ímpares preservados na mesma posição
    assert sort_even([4, 9, 2, 8]) == [2, 9, 4, 8]


def test_r1_tamanho_impar_ultimo_elemento_par_entra_no_if_final():
    # len(evens) > len(odds): último par deve ser anexado
    assert sort_even([9, 1, 5, 2, 3]) == [3, 1, 5, 2, 9]


def test_r1_tamanho_impar_ja_ordenado():
    assert sort_even([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_tamanho_impar_pares_descendentes():
    assert sort_even([5, 0, 4, 0, 3]) == [3, 0, 4, 0, 5]


def test_r1_pares_com_valores_repetidos():
    assert sort_even([3, 1, 3, 1, 1, 1]) == [1, 1, 1, 1, 3, 1]


def test_r1_valores_negativos():
    assert sort_even([-1, -5, -3, -2]) == [-3, -5, -1, -2]


def test_r1_valores_zero_e_negativos_nos_pares():
    assert sort_even([0, 10, -4, 20, 2, 30]) == [-4, 10, 0, 20, 2, 30]


def test_r1_floats_nos_pares():
    assert sort_even([2.5, 1.0, 1.5, 3.0]) == [1.5, 1.0, 2.5, 3.0]


def test_r1_strings_nos_pares():
    assert sort_even(["c", "x", "a", "y", "b", "z"]) == ["a", "x", "b", "y", "c", "z"]


def test_r1_nao_modifica_lista_de_entrada():
    # Comportamento atual: evens é cópia (fatiamento), entrada não é alterada
    entrada = [5, 6, 3, 4]
    sort_even(entrada)
    assert entrada == [5, 6, 3, 4]


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = sort_even(entrada)
    assert resultado is not entrada


def test_r1_lista_com_mesmo_tamanho_de_pares_e_impares_grande():
    entrada = [9, 0, 8, 1, 7, 2, 6, 3]
    assert sort_even(entrada) == [6, 0, 7, 1, 8, 2, 9, 3]


def test_r1_tamanho_par_grande_com_ultimo_par_maior():
    entrada = [10, 1, 2, 2, 3, 3, 4, 4, 1]
    assert sort_even(entrada) == [1, 1, 2, 2, 3, 3, 4, 4, 10]


# Entradas inválidas: o código não as trata explicitamente.


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(5)


def test_r1_tipos_misturados_nos_pares_levanta_type_error():
    # sort() compara elementos; inteiro vs string não é comparável
    with pytest.raises(TypeError):
        sort_even([1, "a", 2, "b"])
