"""Testes de regressão para sort_array (HumanEval/116).

Fixam o comportamento atual: ordenação por quantidade de bits '1' na
representação binária (ascendente) e, em caso de empate, pelo valor decimal.
"""
import pytest

from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------







# ---------------------------------------------------------------------------
# R1 — Caminho de ordenação por quantidade de bits (chave principal)
# ---------------------------------------------------------------------------

def test_r1_ordena_por_quantidade_de_bits_um_ascendente():
    # popcount: 1->1, 2->1, 4->1, 3->2, 7->3, 15->4
    assert sort_array([15, 7, 3, 4, 2, 1]) == [1, 2, 4, 3, 7, 15]


def test_r1_quantidade_de_bits_tem_precedencia_sobre_valor():
    # 8 (1000) tem 1 bit e vem antes de 3 (11) com 2 bits, mesmo sendo maior.
    assert sort_array([3, 8]) == [8, 3]


def test_r1_menos_bits_menor_valor_vem_antes_de_mais_bits_menor_valor():
    # 16 (1 bit) antes de 3 (2 bits), que antes de 7 (3 bits)
    assert sort_array([7, 3, 16]) == [16, 3, 7]


# ---------------------------------------------------------------------------
# R1 — Caminho de desempate pelo valor decimal
# ---------------------------------------------------------------------------

def test_r1_desempate_por_valor_decimal_mesmo_numero_de_bits():
    # 3 (11), 5 (101), 6 (110): todos com 2 bits -> ordem por valor
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_desempate_por_valor_com_valores_iguais_preserva_multiplicidade():
    assert sort_array([3, 3, 1, 1]) == [1, 1, 3, 3]


def test_r1_desempate_potencias_de_dois_todas_com_um_bit():
    assert sort_array([64, 1, 8, 2, 32, 4, 16, 128]) == [1, 2, 4, 8, 16, 32, 64, 128]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de bits (0, 1, potências de dois, fronteiras)
# ---------------------------------------------------------------------------

def test_r1_zero_tem_zero_bits_e_vem_primeiro():
    assert sort_array([1, 0]) == [0, 1]


def test_r1_um_tem_um_bit_fronteira_com_zero():
    assert sort_array([1, 0, 0, 1]) == [0, 0, 1, 1]


def test_r1_fronteira_entre_2_e_3_bits_de_um():
    # 2^k - 1 tem k bits; 2^k tem 1 bit. Testa a transição.
    assert sort_array([7, 8, 15, 16]) == [8, 16, 7, 15]


def test_r1_potencia_de_dois_muito_grande_conta_um_bit():
    assert sort_array([2**40, 2**40 - 1]) == [2**40, 2**40 - 1]


def test_r1_numero_com_todos_bits_ativos_vem_por_ultimo():
    assert sort_array([255, 127, 1]) == [1, 127, 255]


# ---------------------------------------------------------------------------
# R1 — Lista vazia e lista unitária (caminhos de laço/retorno triviais)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_lista_com_um_elemento_retorna_o_mesmo_elemento():
    assert sort_array([42]) == [42]


def test_r1_lista_com_um_zero():
    assert sort_array([0]) == [0]


# ---------------------------------------------------------------------------
# R1 — Números negativos (comportamento atual: bin() ignora o sinal)
# ---------------------------------------------------------------------------

def test_r1_negativo_usa_modulo_para_contagem_de_bits():
    # -1 e 1 têm ambos 1 bit '1'; desempate por valor: -1 < 1
    assert sort_array([1, -1]) == [-1, 1]


def test_r1_negativos_e_positivos_misturados_seguem_popcount_do_modulo():
    # popcount: -3->2, 2->1, -4->1, 5->2
    # ordem: 2 e -4 (1 bit) -> -4 < 2 ; depois -3 e 5 (2 bits) -> -3 < 5
    assert sort_array([5, -3, 2, -4]) == [-4, 2, -3, 5]


def test_r1_negativo_com_mesmo_modulo_que_positivo_empata_em_bits():
    # bin(-6)[2:] == '110' -> 2 bits; 3 -> '11' -> 2 bits; desempate: -6 < 3
    assert sort_array([3, -6]) == [-6, 3]


# ---------------------------------------------------------------------------
# R1 — Estabilidade e determinismo da ordenação
# ---------------------------------------------------------------------------

def test_r1_nao_modifica_lista_original():
    entrada = [5, 3, 1]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_nao_o_mesmo_objeto():
    entrada = [2, 1]
    assert sort_array(entrada) is not entrada


def test_r1_ordenacao_e_idempotente():
    entrada = [9, 1, 6, 3, 12, 0]
    uma_vez = sort_array(entrada)
    assert sort_array(uma_vez) == uma_vez


def test_r1_resultado_e_permutacao_da_entrada():
    entrada = [9, 1, 6, 3, 12, 0, 1]
    assert sorted(sort_array(entrada)) == sorted(entrada)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: propagação de exceções)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_elemento_nao_inteiro_levanta_type_error():
    # bin() só aceita int (ou objetos com __index__)
    with pytest.raises(TypeError):
        sort_array([1, 2.5, 3])


def test_r1_elemento_string_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(["1", "2"])
