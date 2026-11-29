import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 — Retorna elementos comuns únicos, em ordem crescente.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_resultado_e_lista():
    assert isinstance(common([1, 2], [2, 3]), list)


def test_r1_resultado_ordenado_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_no_resultado():
    assert common([2, 2, 2, 3], [2, 2, 3, 3]) == [2, 3]


def test_r1_elementos_comuns_com_uma_ocorrencia_so():
    assert common([1, 2, 3], [3, 2, 1]) == [1, 2, 3]


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço duplo (for e1 / for e2 / if e1 == e2)
# ---------------------------------------------------------------------------

def test_r1_listas_sem_elementos_em_comum_retorna_vazia():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_primeira_lista_vazia_retorna_vazia():
    assert common([], [1, 2, 3]) == []


def test_r1_segunda_lista_vazia_retorna_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_vazias_retorna_vazia():
    assert common([], []) == []


def test_r1_listas_identicas_retorna_elementos_unicos_ordenados():
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_r1_um_elemento_em_comum_unico():
    assert common([7], [7]) == [7]


def test_r1_elemento_presente_so_em_l1_nao_entra():
    assert common([1, 2, 3], [2]) == [2]


def test_r1_elemento_presente_so_em_l2_nao_entra():
    assert common([2], [1, 2, 3]) == [2]


def test_r1_primeiro_elemento_de_l1_comum_e_ultimo_de_l2():
    assert common([1, 9], [5, 1]) == [1]


def test_r1_ultimo_elemento_de_l1_comum_e_primeiro_de_l2():
    assert common([5, 9], [9, 1]) == [9]


def test_r1_comparacao_por_igualdade_de_valor():
    assert common([1, 2], [1.0, 2.0]) == [1, 2]


def test_r1_inteiros_negativos_e_zero():
    assert common([-3, 0, 4], [0, -3, 8]) == [-3, 0]


def test_r1_strings_em_comum():
    assert common(["b", "a", "c"], ["c", "a", "z"]) == ["a", "c"]


def test_r1_resultado_nao_altera_listas_de_entrada():
    l1 = [3, 1, 2]
    l2 = [2, 3]
    common(l1, l2)
    assert l1 == [3, 1, 2]
    assert l2 == [2, 3]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código não valida tipos; o comportamento atual
# ao receber não iteráveis ou None deve ser preservado (TypeError).
# ---------------------------------------------------------------------------

def test_r1_l1_none_levanta_type_error():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_l2_none_levanta_type_error():
    with pytest.raises(TypeError):
        common([1, 2], None)


def test_r1_l1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        common(5, [1, 2])


def test_r1_l2_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        common([1, 2], 5)


def test_r1_elementos_nao_hasheaveis_levantam_type_error():
    # set.add exige elementos hasheáveis; listas aninhadas não são aceitas.
    with pytest.raises(TypeError):
        common([[1], [2]], [[1], [2]])
