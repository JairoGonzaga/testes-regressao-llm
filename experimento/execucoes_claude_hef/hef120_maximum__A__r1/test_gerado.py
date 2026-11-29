import pytest
from alvo import maximum


# ---------------------------------------------------------------------------
# R1 — Retorna uma lista ordenada de tamanho k com os k maiores números de arr
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_valores_negativos_e_positivos():
    # Exemplo 1 da docstring
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_valores_repetidos():
    # Exemplo 2 da docstring: repetições são contadas como elementos distintos
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_k_igual_a_1():
    # Exemplo 3 da docstring
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    arr = [10, 1, 7, 3, 9, 5]
    resultado = maximum(arr, 4)
    assert resultado == sorted(resultado)


def test_r1_seleciona_os_k_maiores_independente_da_ordem_de_entrada():
    arr = [1, 9, 2, 8, 3, 7]
    assert maximum(arr, 3) == [7, 8, 9]


def test_r1_retorna_lista():
    assert isinstance(maximum([1, 2, 3], 2), list)


def test_r1_retorna_tamanho_k():
    arr = [5, -2, 8, 0, 3]
    for k in range(0, len(arr) + 1):
        assert len(maximum(arr, k)) == k


def test_r1_nao_altera_a_lista_original():
    arr = [3, 1, 2]
    copia = list(arr)
    maximum(arr, 2)
    assert arr == copia


# ---------------------------------------------------------------------------
# R2 — Valores-limite de k (0 <= k <= len(arr))
# ---------------------------------------------------------------------------

def test_r2_k_igual_a_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r2_k_igual_ao_tamanho_do_array_retorna_todos_ordenados():
    arr = [4, -1, 3, 0]
    assert maximum(arr, len(arr)) == [-1, 0, 3, 4]


def test_r2_k_igual_a_um_com_um_unico_elemento():
    assert maximum([7], 1) == [7]


def test_r2_k_igual_a_zero_com_array_de_um_elemento():
    assert maximum([7], 0) == []


# ---------------------------------------------------------------------------
# R3 — Limites dos elementos do array ([-1000, 1000]) e tamanho ([1, 1000])
# ---------------------------------------------------------------------------

def test_r3_elementos_nos_limites_inferior_e_superior():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_r3_todos_elementos_no_limite_inferior():
    assert maximum([-1000, -1000, -1000], 2) == [-1000, -1000]


def test_r3_array_com_tamanho_maximo_1000():
    arr = list(range(-500, 500))  # 1000 elementos dentro de [-1000, 1000]
    assert len(arr) == 1000
    assert maximum(arr, 3) == [497, 498, 499]


def test_r3_array_de_tamanho_minimo_1_com_k_1():
    assert maximum([-1000], 1) == [-1000]


# ---------------------------------------------------------------------------
# R4 — Elementos repetidos são tratados como ocorrências distintas
# ---------------------------------------------------------------------------

def test_r4_repeticoes_do_maximo_sao_contadas():
    assert maximum([5, 5, 5, 1], 3) == [5, 5, 5]


def test_r4_repeticoes_misturadas_com_menores():
    assert maximum([2, 2, 1, 3, 3], 3) == [2, 3, 3]
