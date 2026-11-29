import pytest
from alvo import sort_third


# R1 - Posições com índice divisível por 3 são ordenadas entre si;
#      as demais posições permanecem inalteradas.


def test_r1_exemplo_docstring_lista_curta_sem_alteracao():
    # Exemplo 1 da docstring: nenhuma troca necessária
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_lista_com_reordenacao():
    # Exemplo 2 da docstring
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_posicoes_nao_divisiveis_por_3_permanecem_iguais():
    entrada = [9, 1, 1, 8, 2, 2, 7, 3, 3]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i]


def test_r1_posicoes_divisiveis_por_3_sao_ordenadas():
    entrada = [9, 1, 1, 8, 2, 2, 7, 3, 3]
    # indices 0,3,6 -> valores 9,8,7 -> ordenados 7,8,9
    assert sort_third(entrada) == [7, 1, 1, 8, 2, 2, 9, 3, 3]


def test_r1_ordenacao_crescente_nas_posicoes_multiplas_de_3():
    entrada = [4, 0, 0, 3, 0, 0, 2, 0, 0, 1]
    # indices 0,3,6,9 -> 4,3,2,1 -> 1,2,3,4
    assert sort_third(entrada) == [1, 0, 0, 2, 0, 0, 3, 0, 0, 4]


# Caminhos-limite: tamanhos de lista


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento_retorna_igual():
    assert sort_third([42]) == [42]


def test_r1_dois_elementos_nao_sao_alterados():
    # Apenas indice 0 e divisivel por 3; indice 1 nao
    assert sort_third([2, 1]) == [2, 1]


def test_r1_tres_elementos_ja_ordenados_no_grupo():
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_tres_elementos_grupo_0_nao_ordenado_sem_alterar_outros():
    # so o indice 0 esta no grupo; ordenar um elemento nao muda nada
    assert sort_third([5, 6, 7]) == [5, 6, 7]


def test_r1_quatro_elementos_grupo_0_e_3():
    # indices 0 e 3 -> valores 4,1 -> ordenados 1,4
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


# Casos de valores repetidos e negativos


def test_r1_valores_repetidos_no_grupo():
    assert sort_third([2, 0, 0, 2, 0, 0, 2]) == [2, 0, 0, 2, 0, 0, 2]


def test_r1_valores_negativos_no_grupo():
    entrada = [0, 1, 2, -5, 3, 4, 10]
    # indices 0,3,6 -> 0,-5,10 -> -5,0,10
    assert sort_third(entrada) == [-5, 1, 2, 0, 3, 4, 10]


def test_r1_valores_zero_e_negativos_misturados():
    entrada = [-1, 7, 7, 0, 7, 7, -3]
    # indices 0,3,6 -> -1,0,-3 -> -3,-1,0
    assert sort_third(entrada) == [-3, 7, 7, -1, 7, 7, 0]


def test_r1_valores_nao_inteiros_sao_ordenados():
    entrada = [2.5, "a", None, 1.5, "b", None, 0.5]
    # Ordenacao de numeros: indices 0,3,6 -> 2.5,1.5,0.5 -> 0.5,1.5,2.5
    assert sort_third(entrada) == [0.5, "a", None, 1.5, "b", None, 2.5]


# Entradas invalidas / tipos diferentes de list


def test_r1_tupla_de_entrada_retorna_lista():
    # list(l) converte a entrada; saida e sempre lista
    resultado = sort_third((5, 6, 3, 4, 8, 9, 2))
    assert isinstance(resultado, list)
    assert resultado == [2, 6, 3, 4, 8, 9, 5]


def test_r1_string_de_entrada_retorna_lista_de_caracteres():
    resultado = sort_third("cba")
    assert resultado == ["c", "b", "a"]


def test_r1_entrada_nao_e_mutada():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_entrada_com_tipos_incomparaveis_levanta_erro():
    # sorted() com tipos incomparaveis no grupo levanta TypeError
    with pytest.raises(TypeError):
        sort_third([1, 0, 0, "x", 0, 0, 2])


def test_r1_none_como_entrada_levanta_erro():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_inteiro_como_entrada_levanta_erro():
    with pytest.raises(TypeError):
        sort_third(5)
