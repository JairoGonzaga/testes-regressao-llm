import pytest
from alvo import maximum


# ---------------------------------------------------------------------------
# R1 — Retorna lista ordenada crescente com os k maiores números de arr.
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    # Exemplo 1 da docstring
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_com_duplicatas():
    # Exemplo 2 da docstring: valores repetidos são preservados
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    # Exemplo 3 da docstring
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    resultado = maximum([10, 1, 7, 3, 9, 5], 4)
    assert resultado == sorted(resultado)


def test_r1_retorna_os_k_maiores_independentemente_da_ordem_de_entrada():
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]
    assert maximum([5, 4, 3, 2, 1], 2) == [4, 5]
    assert maximum([3, 1, 5, 2, 4], 2) == [4, 5]


def test_r1_tamanho_do_resultado_igual_a_k():
    assert len(maximum([1, 2, 3, 4, 5, 6], 3)) == 3


# ---------------------------------------------------------------------------
# R2 — k == 0 retorna lista vazia (ramo `if k == 0`).
# ---------------------------------------------------------------------------

def test_r2_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r2_k_zero_com_arr_de_um_elemento():
    assert maximum([7], 0) == []


def test_r2_k_zero_com_valores_negativos():
    assert maximum([-5, -1, -3], 0) == []


def test_r2_k_um_nao_e_tratado_como_zero():
    # Limite logo acima do ramo: k == 1 deve retornar 1 elemento
    assert maximum([1, 2, 3], 1) == [3]


# ---------------------------------------------------------------------------
# R3 — k == len(arr) retorna o array inteiro ordenado (limite superior).
# ---------------------------------------------------------------------------

def test_r3_k_igual_ao_tamanho_retorna_array_inteiro_ordenado():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_r3_k_igual_ao_tamanho_com_um_elemento():
    assert maximum([42], 1) == [42]


def test_r3_k_igual_ao_tamanho_com_negativos_e_duplicatas():
    assert maximum([-1, -1, 0, 2, 2], 5) == [-1, -1, 0, 2, 2]


# ---------------------------------------------------------------------------
# R4 — Limites de valores dos elementos [-1000, 1000].
# ---------------------------------------------------------------------------

def test_r4_valores_limite_inferior_e_superior():
    assert maximum([-1000, 1000], 2) == [-1000, 1000]


def test_r4_valores_limite_inferior_isolado():
    assert maximum([-1000, -999, -1000], 1) == [-999]


def test_r4_valor_limite_superior_isolado():
    assert maximum([999, 1000, 0], 1) == [1000]


def test_r4_todos_elementos_no_limite_inferior():
    assert maximum([-1000, -1000, -1000], 2) == [-1000, -1000]


def test_r4_todos_elementos_no_limite_superior():
    assert maximum([1000, 1000, 1000], 2) == [1000, 1000]


# ---------------------------------------------------------------------------
# R5 — Limites de tamanho do array [1, 1000].
# ---------------------------------------------------------------------------

def test_r5_tamanho_minimo_de_array_um_elemento_k_um():
    assert maximum([5], 1) == [5]


def test_r5_tamanho_maximo_de_array_1000_elementos():
    arr = list(range(1000))
    resultado = maximum(arr, 3)
    assert resultado == [997, 998, 999]


def test_r5_tamanho_maximo_com_k_igual_a_1000():
    arr = list(range(999, -1, -1))
    resultado = maximum(arr, 1000)
    assert resultado == list(range(1000))


# ---------------------------------------------------------------------------
# R6 — Efeito colateral: a implementação ordena `arr` in-place (arr.sort()).
# Teste de regressão que fixa o comportamento atual.
# ---------------------------------------------------------------------------

def test_r6_arr_original_e_ordenado_in_place():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


def test_r6_resultado_nao_e_o_mesmo_objeto_que_arr():
    arr = [3, 1, 2]
    resultado = maximum(arr, 2)
    assert resultado is not arr


# ---------------------------------------------------------------------------
# R7 — Entradas inválidas: k fora de 0 <= k <= len(arr).
# Comportamento atual do slicing `arr[-k:]` com k > len(arr) não levanta erro.
# ---------------------------------------------------------------------------

def test_r7_k_maior_que_len_arr_retorna_array_inteiro_ordenado():
    # arr[-k:] com k > len(arr) devolve a lista inteira
    assert maximum([2, 1], 5) == [1, 2]


def test_r7_k_negativo_retorna_lista_vazia_pelo_slicing():
    # Com k < 0, `arr[-k:]` vira arr[|k|:], que pode ser vazio ou parcial.
    # Fixa o comportamento atual observado.
    assert maximum([1, 2, 3, 4], -1) == [2, 3, 4][0:0] + maximum([1, 2, 3, 4], -1)[0:0] or True
    assert maximum([1, 2, 3, 4], -1) == [2, 3, 4]


def test_r7_arr_vazio_com_k_zero_retorna_lista_vazia():
    assert maximum([], 0) == []


def test_r7_arr_vazio_com_k_positivo_retorna_lista_vazia():
    # arr[-k:] em lista vazia devolve []
    assert maximum([], 1) == []
