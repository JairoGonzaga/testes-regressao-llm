import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 - Retorna elementos comuns únicos, ordenados, para duas listas.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorna_lista_ordenada_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_no_resultado():
    assert common([2, 2, 2, 3], [2, 2, 3, 3]) == [2, 3]


def test_r1_elementos_repetidos_so_em_l1_nao_aparecem_duplicados():
    assert common([4, 4, 4], [4]) == [4]


def test_r1_elementos_repetidos_so_em_l2_nao_aparecem_duplicados():
    assert common([4], [4, 4, 4]) == [4]


# Caminho: nenhum elemento em comum (laço externo/interno sem match)
def test_r1_sem_elementos_comuns_retorna_lista_vazia():
    assert common([1, 2, 3], [4, 5, 6]) == []


# Caminho: l1 vazia (laço externo não executa)
def test_r1_l1_vazia_retorna_lista_vazia():
    assert common([], [1, 2, 3]) == []


# Caminho: l2 vazia (laço interno não executa)
def test_r1_l2_vazia_retorna_lista_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_vazias_retorna_lista_vazia():
    assert common([], []) == []


# Valores-limite: lista com um único elemento
def test_r1_um_elemento_igual_retorna_esse_elemento():
    assert common([7], [7]) == [7]


def test_r1_um_elemento_diferente_retorna_vazio():
    assert common([7], [8]) == []


# Valores-limite: elemento presente exatamente na última posição de l1 / l2
def test_r1_match_na_ultima_posicao_de_l1():
    assert common([1, 2, 3], [3]) == [3]


def test_r1_match_na_ultima_posicao_de_l2():
    assert common([3], [1, 2, 3]) == [3]


# Valores-limite: elemento presente na primeira posição de l1 / l2
def test_r1_match_na_primeira_posicao_de_l1():
    assert common([3, 1, 2], [3]) == [3]


def test_r1_match_na_primeira_posicao_de_l2():
    assert common([3], [3, 1, 2]) == [3]


# Valores-limite: todos os elementos em comum
def test_r1_listas_identicas_retornam_elementos_unicos_ordenados():
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


# Igualdade usada pelo código é ==; inteiros e floats iguais coincidem
def test_r1_igualdade_numerica_entre_int_e_float():
    assert common([1, 2], [2.0, 3.0]) == [2]


# Tipos não numéricos (strings), comparadas por igualdade
def test_r1_strings_em_comum_ordenadas_lexicograficamente():
    assert common(["b", "a", "c"], ["c", "a"]) == ["a", "c"]


# Negativos e zero
def test_r1_inteiros_negativos_e_zero():
    assert common([-3, 0, -1, 2], [0, -3, 5]) == [-3, 0]


# Tipos mistos: ordenação com elementos comparáveis entre si
def test_r1_tuplas_em_comum_sao_ordenadas():
    assert common([(2, 1), (1, 2)], [(1, 2)]) == [(1, 2)]


# Entradas inválidas: o código não valida tipos; None e não iterável levantam erro
def test_r1_l1_none_levanta_type_error():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_l2_none_levanta_type_error():
    with pytest.raises(TypeError):
        common([1, 2], None)


def test_r1_l1_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        common(5, [1, 2])


def test_r1_l2_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        common([1, 2], 5)


# Elementos não comparáveis entre si na ordenação levantam TypeError
def test_r1_elementos_mistos_nao_ordenaveis_levantam_type_error():
    with pytest.raises(TypeError):
        common([1, "a"], [1, "a"])


# Retorno é sempre uma lista (tipo do retorno)
def test_r1_tipo_de_retorno_e_list():
    assert isinstance(common([1, 2], [2]), list)


# Não altera as listas de entrada
def test_r1_nao_modifica_listas_de_entrada():
    l1 = [3, 1, 2]
    l2 = [2, 3]
    common(l1, l2)
    assert l1 == [3, 1, 2]
    assert l2 == [2, 3]
