import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenação por quantidade de bits 1 (ascendente) e, em empate, por valor decimal
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    # Exemplo da docstring: [1, 5, 2, 3, 4] -> [1, 2, 3, 4, 5]
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_docstring_2_negativos():
    # Exemplo da docstring com negativos: comportamento atual de bin(x)
    # para negativos usa o módulo, e o desempate é pelo valor decimal.
    assert sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]


def test_r1_exemplo_docstring_3_com_zero():
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_ordena_por_quantidade_de_uns():
    # 7 (111) tem 3 uns, 8 (1000) tem 1 um, 3 (11) tem 2 uns
    assert sort_array([7, 8, 3]) == [8, 3, 7]


def test_r1_desempate_por_valor_decimal():
    # 1, 2, 4, 8 têm todos um único bit 1 -> desempate pelo valor
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_r1_desempate_mesmo_numero_de_uns_valores_diferentes():
    # 3 (11) e 5 (101) e 6 (110) têm dois uns -> ordenados por valor
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_mistura_de_contagens_e_desempate():
    # contagens: 0->0, 1->1, 2->1, 3->2, 4->1, 5->2, 7->3
    entrada = [7, 5, 4, 3, 2, 1, 0]
    esperado = [0, 1, 2, 4, 3, 5, 7]
    assert sort_array(entrada) == esperado


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite da expressão de ordenação
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    assert sort_array([42]) == [42]


def test_r1_zero_tem_zero_uns():
    # bin(0)[2:] == '0' -> count('1') == 0; deve vir antes de qualquer outro valor
    assert sort_array([1, 0]) == [0, 1]


def test_r1_zero_isolado():
    assert sort_array([0]) == [0]


def test_r1_potencias_de_dois_limite_de_um_bit():
    # Todas com exatamente um bit 1: ordenação puramente decimal
    assert sort_array([16, 1, 64, 4, 32, 2, 8]) == [1, 2, 4, 8, 16, 32, 64]


def test_r1_numeros_com_todos_bits_um_no_limite():
    # 1 (1), 3 (11), 7 (111), 15 (1111): contagem crescente = valor crescente
    assert sort_array([15, 7, 3, 1]) == [1, 3, 7, 15]


def test_r1_valor_limite_entre_contagens_adjacentes():
    # 6 (110, 2 uns) vs 8 (1000, 1 um): o de menos uns vem primeiro mesmo sendo maior
    assert sort_array([6, 8]) == [8, 6]


def test_r1_valores_iguais_sao_preservados():
    # Duplicatas: ordem final consistente com a chave
    assert sort_array([3, 3, 1, 1]) == [1, 1, 3, 3]


def test_r1_todos_iguais():
    assert sort_array([5, 5, 5]) == [5, 5, 5]


def test_r1_ordem_de_entrada_nao_afeta_resultado():
    # Mesmo multiconjunto em ordens diferentes -> mesmo resultado
    a = sort_array([9, 1, 6, 3, 0])
    b = sort_array([0, 3, 6, 1, 9])
    assert a == b == [0, 1, 3, 6, 9]


def test_r1_nao_modifica_lista_original():
    entrada = [5, 1, 3]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [2, 1]
    resultado = sort_array(entrada)
    assert resultado is not entrada


def test_r1_tupla_de_entrada_retorna_lista():
    # sorted() aceita iteráveis e sempre devolve lista
    assert sort_array((7, 1, 3)) == [1, 3, 7]


# ---------------------------------------------------------------------------
# R1 — Entradas com negativos (comportamento atual de bin() com sinal)
# ---------------------------------------------------------------------------

def test_r1_negativos_usam_representacao_com_sinal():
    # bin(-1)[2:] == '1' (contagem 1); bin(-2)[2:] == '10' (contagem 1)
    # bin(-3)[2:] == '11' (contagem 2)
    assert sort_array([-3, -1, -2]) == [-2, -1, -3]


def test_r1_negativo_e_positivo_mesmo_modulo():
    # -5 e 5 têm mesma contagem (bin(-5)[2:] == '101'), desempate decimal
    assert sort_array([5, -5]) == [-5, 5]


def test_r1_mistura_negativos_positivos_e_zero():
    entrada = [0, -1, 1, -2, 2]
    # contagens: 0->0, -1->1, 1->1, -2->1, 2->1; desempate decimal
    assert sort_array(entrada) == [0, -2, -1, 1, 2]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: o código não valida)
# ---------------------------------------------------------------------------

def test_entrada_invalida_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_entrada_invalida_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)


def test_entrada_invalida_float_levanta_value_error():
    # bin() só aceita int; floats levantam TypeError
    with pytest.raises(TypeError):
        sort_array([1.5, 2])


def test_entrada_invalida_string_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(["1", "2"])
