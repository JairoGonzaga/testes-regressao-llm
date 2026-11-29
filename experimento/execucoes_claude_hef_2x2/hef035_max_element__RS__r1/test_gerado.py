import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista.


def test_r1_exemplo_da_docstring_inteiros_positivos():
    # Exemplo 1 da docstring
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_da_docstring_lista_mista():
    # Exemplo 2 da docstring
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


# Caminho: lista de um único elemento (laço executa uma vez, nenhuma atualização)


def test_r1_lista_com_um_elemento_positivo():
    assert max_element([7]) == 7


def test_r1_lista_com_um_elemento_negativo():
    assert max_element([-7]) == -7


def test_r1_lista_com_um_elemento_zero():
    assert max_element([0]) == 0


# Caminho: if e > m verdadeiro (atualização de m) e falso (m mantido)


def test_r1_maximo_no_primeiro_elemento_if_falso_sempre():
    # Nenhum elemento posterior supera o primeiro
    assert max_element([10, 1, 2, 3, 4]) == 10


def test_r1_maximo_no_ultimo_elemento_if_verdadeiro_no_fim():
    assert max_element([1, 2, 3, 4, 10]) == 10


def test_r1_maximo_no_meio_da_lista():
    assert max_element([1, 9, 3]) == 9


def test_r1_atualizacoes_sucessivas_de_m():
    # Cada elemento supera o anterior: m é atualizado várias vezes
    assert max_element([1, 2, 3, 4, 5]) == 5


def test_r1_elementos_decrescentes_m_nunca_atualizado_apos_primeiro():
    assert max_element([5, 4, 3, 2, 1]) == 5


# Valores-limite da comparação e > m


def test_r1_elementos_iguais_ao_maximo_retorna_o_valor():
    # e > m é falso para iguais; o retorno deve ser o mesmo valor
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_empate_no_maximo_com_duplicata_depois_do_primeiro():
    assert max_element([2, 8, 8, 1]) == 8


def test_r1_diferenca_minima_acima_do_primeiro():
    # Limite: e exatamente um acima de m
    assert max_element([3, 4]) == 4


def test_r1_diferenca_minima_abaixo_do_primeiro():
    # Limite: e exatamente um abaixo de m
    assert max_element([4, 3]) == 4


# Valores negativos, zero e misturados


def test_r1_todos_negativos_retorna_o_menos_negativo():
    assert max_element([-10, -3, -7, -20]) == -3


def test_r1_zero_como_maximo_com_negativos():
    assert max_element([-5, -1, 0, -3]) == 0


def test_r1_negativo_maior_que_zero_nao_existe_zero_no_maximo():
    assert max_element([-5, -2, -9]) == -2


def test_r1_mistura_positivos_negativos_e_zero():
    assert max_element([0, -1, 1, -2, 2]) == 2


# Valores grandes e não ordenados


def test_r1_valores_grandes():
    assert max_element([10**9, 10**6, 10**12, 10**3]) == 10**12


def test_r1_lista_desordenada_com_maximo_no_inicio_do_meio_e_fim():
    assert max_element([50, 3, 99, 12, 77]) == 99


# Tipos numéricos não inteiros (comparação com > funciona para float)


def test_r1_floats_retorna_maior_float():
    assert max_element([1.5, 2.25, -0.5, 2.0]) == 2.25


def test_r1_float_e_inteiro_misturados():
    assert max_element([1, 2.5, 2]) == 2.5


# Entradas inválidas (comportamento atual do código)


def test_r1_lista_vazia_levanta_index_error():
    # O código acessa l[0] sem verificação
    with pytest.raises(IndexError):
        max_element([])


def test_r1_lista_com_tipos_incomparaveis_levanta_type_error():
    # Comparação entre str e int não é suportada
    with pytest.raises(TypeError):
        max_element([1, "a", 3])


def test_r1_argumento_none_levanta_type_error():
    # None não é subscritável
    with pytest.raises(TypeError):
        max_element(None)
