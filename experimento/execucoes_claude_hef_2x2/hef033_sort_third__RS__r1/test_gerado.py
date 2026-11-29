import pytest
from alvo import sort_third


# ---------------------------------------------------------------------------
# R1 - Posições com índice divisível por 3 são ordenadas entre si;
#      as demais posições permanecem inalteradas.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sem_reordenacao():
    # Exemplo da docstring: [1, 2, 3] já está ordenado nas posições 0, 3...
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_com_reordenacao():
    # Exemplo da docstring: posições 0, 3, 6 = [5, 4, 2] -> [2, 4, 5]
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_posicoes_nao_divisiveis_por_3_permanecem_iguais():
    entrada = [9, 1, 8, 7, 2, 6, 5, 4, 3]
    resultado = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert resultado[i] == entrada[i]


def test_r1_posicoes_divisiveis_por_3_ficam_ordenadas_entre_si():
    entrada = [9, 1, 8, 7, 2, 6, 5, 4, 3]
    resultado = sort_third(entrada)
    # posições 0, 3, 6 -> valores originais [9, 7, 5] -> ordenados [5, 7, 9]
    assert resultado[0::3] == [5, 7, 9]


def test_r1_valores_nas_posicoes_multiplas_de_3_sao_permutacao_dos_originais():
    entrada = [10, 3, 7, 1, 8, 2, 4, 9, 6]
    resultado = sort_third(entrada)
    assert sorted(resultado[::3]) == sorted(entrada[::3])


# ---------------------------------------------------------------------------
# R1 (caminho) - Lista vazia
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_third([]) == []


# ---------------------------------------------------------------------------
# R1 (valores-limite de tamanho) - 1, 2 e 3 elementos
# ---------------------------------------------------------------------------

def test_r1_um_elemento_permanece_igual():
    assert sort_third([42]) == [42]


def test_r1_dois_elementos_nao_sao_reordenados():
    # Só o índice 0 é divisível por 3 -> nada a reordenar
    assert sort_third([2, 1]) == [2, 1]


def test_r1_tres_elementos_com_primeiro_maior_que_ultimo_sao_reordenados():
    # Índices 0 e 3 não existem com 3 elementos: só o índice 0 é múltiplo de 3
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_quatro_elementos_ordena_indices_0_e_3():
    # Índices múltiplos de 3: 0 e 3 -> valores [4, 1] -> [1, 4]
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


# ---------------------------------------------------------------------------
# R1 (caminho) - Lista já ordenada nas posições múltiplas de 3
# ---------------------------------------------------------------------------

def test_r1_posicoes_multiplas_de_3_ja_ordenadas_nao_mudam():
    entrada = [1, 9, 9, 2, 9, 9, 3, 9, 9]
    assert sort_third(entrada) == entrada


def test_r1_posicoes_multiplas_de_3_em_ordem_decrescente_sao_invertidas():
    entrada = [3, 0, 0, 2, 0, 0, 1, 0, 0]
    assert sort_third(entrada) == [1, 0, 0, 2, 0, 0, 3, 0, 0]


# ---------------------------------------------------------------------------
# R1 (caminho) - Duplicatas
# ---------------------------------------------------------------------------

def test_r1_valores_duplicados_nas_posicoes_multiplas_de_3():
    entrada = [5, 1, 1, 5, 1, 1, 5, 1, 1]
    assert sort_third(entrada) == [5, 1, 1, 5, 1, 1, 5, 1, 1]


def test_r1_valores_duplicados_com_reordenacao():
    entrada = [2, 0, 0, 1, 0, 0, 2, 0, 0]
    assert sort_third(entrada) == [1, 0, 0, 2, 0, 0, 2, 0, 0]


# ---------------------------------------------------------------------------
# R1 (caminho) - Números negativos e zero
# ---------------------------------------------------------------------------

def test_r1_inteiros_negativos_e_zero_nas_posicoes_multiplas_de_3():
    entrada = [0, 1, 1, -5, 1, 1, 3, 1, 1]
    # posições 0, 3, 6 -> [0, -5, 3] -> [-5, 0, 3]
    assert sort_third(entrada) == [-5, 1, 1, 0, 1, 1, 3, 1, 1]


# ---------------------------------------------------------------------------
# R1 (caminho) - Tipos de elementos (floats, strings, misto)
# ---------------------------------------------------------------------------

def test_r1_floats_nas_posicoes_multiplas_de_3():
    entrada = [3.5, 0.0, 0.0, 1.25, 0.0, 0.0, 2.0, 0.0, 0.0]
    assert sort_third(entrada) == [1.25, 0.0, 0.0, 2.0, 0.0, 0.0, 3.5, 0.0, 0.0]


def test_r1_strings_nas_posicoes_multiplas_de_3():
    entrada = ["c", "x", "x", "a", "x", "x", "b", "x", "x"]
    assert sort_third(entrada) == ["a", "x", "x", "b", "x", "x", "c", "x", "x"]


def test_r1_mistura_de_tipos_numericos_em_posicoes_multiplas_de_3():
    # int e float são comparáveis em Python
    entrada = [2.5, 0, 0, 1, 0, 0, 3, 0, 0]
    assert sort_third(entrada) == [1, 0, 0, 2.5, 0, 0, 3, 0, 0]


# ---------------------------------------------------------------------------
# R1 (invariantes) - A função não altera a lista original (cópia via list(l))
# ---------------------------------------------------------------------------

def test_r1_nao_altera_lista_de_entrada():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_instancia_de_lista():
    entrada = [1, 2, 3]
    resultado = sort_third(entrada)
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 (entradas aceitas por list(l)) - Tuplas são convertidas para lista
# ---------------------------------------------------------------------------

def test_r1_aceita_tupla_e_retorna_lista():
    resultado = sort_third((5, 6, 3, 4, 8, 9, 2))
    assert resultado == [2, 6, 3, 4, 8, 9, 5]
    assert isinstance(resultado, list)


def test_r1_aceita_range_e_retorna_lista():
    resultado = sort_third(range(5))
    assert resultado == [0, 1, 2, 3, 4]
    assert isinstance(resultado, list)


# ---------------------------------------------------------------------------
# Entradas inválidas - Comportamento atual do código
# ---------------------------------------------------------------------------

def test_entrada_invalida_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third(None)


def test_entrada_invalida_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third(5)


def test_entrada_invalida_lista_com_tipos_incomparaveis_levanta_type_error():
    # Em posições múltiplas de 3, int e str não são comparáveis
    with pytest.raises(TypeError):
        sort_third([1, 0, 0, "a", 0, 0, 2, 0, 0])


def test_entrada_invalida_string_nao_e_lista_mas_retorna_lista_de_caracteres():
    # list("abc") é aceito pelo código; posições 0 e 3 não existem em 3 chars,
    # só o índice 0 é múltiplo de 3 -> comportamento atual preservado
    assert sort_third("abc") == ["a", "b", "c"]
