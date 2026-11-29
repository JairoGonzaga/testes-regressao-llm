import pytest
from alvo import sort_even


# R1 — Índices ímpares permanecem iguais; índices pares são ordenados entre si.

# --- Exemplos da docstring ---

def test_r1_docstring_exemplo_1_lista_impar():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2_lista_par():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


# --- Caminho: lista vazia (laço não executa, sem sobra) ---

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_even([]) == []


# --- Caminho: um único elemento (evens tem 1, odds vazio -> if de sobra é verdadeiro) ---

def test_r1_um_elemento_retorna_o_mesmo_elemento():
    assert sort_even([7]) == [7]


def test_r1_um_elemento_negativo():
    assert sort_even([-3]) == [-3]


# --- Caminho: dois elementos (len(evens) == len(odds), if de sobra é falso) ---

def test_r1_dois_elementos_em_ordem():
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_fora_de_ordem_nao_sao_reordenados_se_forem_pares_unicos():
    # Apenas um índice par -> nada a ordenar entre pares; ímpar fica igual.
    assert sort_even([9, 4]) == [9, 4]


# --- Caminho: len(evens) > len(odds) (sobra de elemento par no final) ---

def test_r1_tres_elementos_sobra_par_final_ordenado():
    assert sort_even([3, 1, 2]) == [2, 1, 3]


def test_r1_cinco_elementos_sobra_par_final():
    assert sort_even([5, 6, 3, 4, 1]) == [1, 6, 3, 4, 5]


# --- Caminho: len(evens) == len(odds) com lista par de tamanho > 2 ---

def test_r1_quatro_elementos_pares_ordenados_e_impares_preservados():
    assert sort_even([8, 7, 6, 5]) == [6, 7, 8, 5]


def test_r1_seis_elementos_mantem_impares_nas_posicoes():
    assert sort_even([10, 1, 4, 2, 0, 3]) == [0, 1, 4, 2, 10, 3]


# --- Valores repetidos e iguais entre pares ---

def test_r1_pares_com_valores_repetidos():
    assert sort_even([2, 9, 2, 8, 1, 7]) == [1, 9, 2, 8, 2, 7]


def test_r1_todos_iguais():
    assert sort_even([4, 4, 4, 4, 4]) == [4, 4, 4, 4, 4]


# --- Valores negativos e zero ---

def test_r1_valores_negativos_e_zero_nos_pares():
    assert sort_even([0, -1, -5, -2, -3]) == [-5, -1, -3, -2, 0]


# --- Ordem já ordenada nos pares não é alterada ---

def test_r1_pares_ja_ordenados_permanecem():
    assert sort_even([1, 5, 2, 6, 3, 7]) == [1, 5, 2, 6, 3, 7]


# --- Ordem decrescente nos pares é invertida ---

def test_r1_pares_em_ordem_decrescente_sao_crescentes():
    assert sort_even([9, 0, 7, 0, 5, 0]) == [5, 0, 7, 0, 9, 0]


# --- Imutabilidade da entrada (a função não deve alterar l) ---

def test_r1_entrada_nao_e_modificada():
    entrada = [5, 6, 3, 4]
    copia = list(entrada)
    sort_even(entrada)
    assert entrada == copia


# --- Tipos de elementos: strings são ordenadas lexicograficamente nos pares ---

def test_r1_strings_nos_indices_pares_sao_ordenadas():
    assert sort_even(["c", "x", "a", "y", "b"]) == ["a", "x", "b", "y", "c"]


# --- Entradas inválidas: o código não valida tipo; comportamento atual é erro ---

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_elementos_de_tipos_mistos_levantam_type_error_ao_ordenar():
    # Pares [1, "a"] não são comparáveis -> sort() levanta TypeError.
    with pytest.raises(TypeError):
        sort_even([1, 0, "a", 0])


def test_r1_entrada_tupla_levanta_erro_no_sort():
    # Tupla não possui método sort -> AttributeError no fatiamento/ordenação.
    with pytest.raises(AttributeError):
        sort_even((3, 1, 2))
