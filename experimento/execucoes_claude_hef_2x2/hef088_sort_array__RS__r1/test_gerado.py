import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento fixado)
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_exemplo_um_elemento_retorna_o_mesmo_elemento():
    assert sort_array([5]) == [5]


def test_r1_exemplo_soma_impar_ordena_crescente():
    # first=2, last=5 -> soma 7 (ímpar) -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_soma_par_ordena_decrescente():
    # first=2, last=6 -> soma 8 (par) -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# ---------------------------------------------------------------------------
# R1 — Caminho `len(array) == 0` (ramo vazio do conditional expression)
# ---------------------------------------------------------------------------

def test_r1_caminho_vazio_retorna_lista_nova_vazia():
    resultado = []
    original = []
    assert sort_array(original) == resultado
    assert sort_array(original) is not original


# ---------------------------------------------------------------------------
# R1 — Caminho de um elemento: soma first+last = 2*x
# ---------------------------------------------------------------------------

def test_r1_um_elemento_par_soma_par_descendente_mantem_valor():
    # x=4 -> soma 8 (par) -> reverse=True, lista de um item
    assert sort_array([4]) == [4]


def test_r1_um_elemento_impar_soma_par_descendente_mantem_valor():
    # x=3 -> soma 6 (par) -> reverse=True
    assert sort_array([3]) == [3]


def test_r1_um_elemento_zero_mantem_valor():
    assert sort_array([0]) == [0]


# ---------------------------------------------------------------------------
# R1 — Fronteira de paridade da soma (ímpar vs. par) nos dois lados
# ---------------------------------------------------------------------------

def test_r1_soma_exatamente_impar_limite_inferior_crescente():
    # soma 1 (ímpar) -> crescente
    assert sort_array([0, 1]) == [0, 1]


def test_r1_soma_exatamente_par_limite_inferior_decrescente():
    # soma 0 (par, menor valor possível) -> decrescente
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_r1_soma_par_com_valores_distintos_decrescente():
    # first=1, last=1 -> soma 2 (par) -> decrescente
    assert sort_array([1, 9, 3, 7, 1]) == [9, 7, 3, 1, 1]


def test_r1_soma_impar_com_valores_distintos_crescente():
    # first=1, last=2 -> soma 3 (ímpar) -> crescente
    assert sort_array([1, 9, 3, 7, 2]) == [1, 2, 3, 7, 9]


def test_r1_soma_par_zero_e_par_decrescente():
    # first=0, last=2 -> soma 2 (par) -> decrescente
    assert sort_array([0, 5, 1, 2]) == [5, 2, 1, 0]


def test_r1_soma_impar_zero_e_impar_crescente():
    # first=0, last=3 -> soma 3 (ímpar) -> crescente
    assert sort_array([0, 5, 1, 3]) == [0, 1, 3, 5]


# ---------------------------------------------------------------------------
# R1 — Não altera a lista original (cópia), incluindo casos de ordenação
# ---------------------------------------------------------------------------

def test_r1_nao_altera_lista_original_caminho_crescente():
    original = [2, 4, 3, 0, 1, 5]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_nao_altera_lista_original_caminho_decrescente():
    original = [2, 4, 3, 0, 1, 5, 6]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_retorna_objeto_novo_e_nao_a_mesma_referencia():
    original = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(original)
    assert resultado is not original


def test_r1_retorno_com_um_elemento_e_objeto_novo():
    original = [7]
    resultado = sort_array(original)
    assert resultado is not original
    assert resultado == [7]


# ---------------------------------------------------------------------------
# R1 — Duplicatas e valores repetidos
# ---------------------------------------------------------------------------

def test_r1_duplicatas_soma_impar_crescente():
    # first=2, last=3 -> soma 5 (ímpar)
    assert sort_array([2, 2, 2, 3]) == [2, 2, 2, 3]


def test_r1_duplicatas_soma_par_decrescente():
    # first=2, last=2 -> soma 4 (par)
    assert sort_array([2, 5, 5, 1, 2]) == [5, 5, 2, 2, 1]


def test_r1_todos_iguais_soma_par_decrescente():
    assert sort_array([4, 4, 4, 4]) == [4, 4, 4, 4]


# ---------------------------------------------------------------------------
# R1 — Valores grandes e ordem já ordenada / invertida
# ---------------------------------------------------------------------------

def test_r1_ja_ordenada_crescente_soma_impar():
    assert sort_array([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_ja_ordenada_decrescente_soma_par():
    assert sort_array([9, 8, 7, 9]) == [9, 9, 8, 7]


def test_r1_valores_grandes_soma_par():
    assert sort_array([1000, 5, 999, 1001]) == [1001, 1000, 999, 5]


def test_r1_valores_grandes_soma_impar():
    assert sort_array([1000, 5, 999, 1001, 1]) == [1, 5, 999, 1000, 1001]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não tratados pela regra
# (comportamento atual: sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)


def test_r1_lista_com_negativos_ordena_pela_soma_atual():
    # Regra fala em não negativos; o comportamento atual aceita negativos.
    # first=-1, last=3 -> soma 2 (par) -> decrescente
    assert sort_array([-1, 0, 3]) == [3, 0, -1]
