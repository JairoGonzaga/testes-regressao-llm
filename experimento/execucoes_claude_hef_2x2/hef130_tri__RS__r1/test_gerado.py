import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 — Caso base: n == 0 retorna [1]
# ---------------------------------------------------------------------------

def test_r1_caso_base_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 — Inicialização: para n >= 1 a lista começa com [1, 3]
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_lista_inicial_um_tres():
    assert tri(1) == [1, 3]


def test_r1_primeiros_dois_valores_sao_1_e_3_para_n_maior_que_um():
    assert tri(5)[:2] == [1, 3]


# ---------------------------------------------------------------------------
# R1 — Tamanho da saída: n + 1 elementos para n >= 1
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 20])
def test_r1_tamanho_da_saida_e_n_mais_um(n):
    assert len(tri(n)) == n + 1


# ---------------------------------------------------------------------------
# R1 — Ramo par: tri(i) = i / 2 + 1 quando i % 2 == 0
# ---------------------------------------------------------------------------

def test_r1_ramo_par_i_dois_resulta_dois():
    assert tri(2) == [1, 3, 2.0]


def test_r1_ramo_par_i_quatro_resulta_tres():
    assert tri(4)[4] == 3.0


@pytest.mark.parametrize("i", [2, 4, 6, 8, 10, 12])
def test_r1_ramo_par_valor_e_i_sobre_dois_mais_um(i):
    assert tri(i)[i] == i / 2 + 1


# ---------------------------------------------------------------------------
# R1 — Ramo ímpar: tri(i) = tri(i-1) + tri(i-2) + (i + 3) / 2 quando i % 2 == 1
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_i_tres_resulta_oito():
    assert tri(3) == [1, 3, 2.0, 8.0]


def test_r1_exemplo_da_docstring_tri_3():
    assert tri(3) == [1, 3, 2, 8]


def test_r1_ramo_impar_i_um_nao_e_calculado_por_formula_mas_inicial():
    # i = 1 não entra no laço (range começa em 2); valor vem da inicialização
    assert tri(1)[1] == 3


def test_r1_ramo_impar_i_cinco_usa_recorrencia_do_codigo():
    resultado = tri(5)
    esperado_i5 = resultado[4] + resultado[3] + (5 + 3) / 2
    assert resultado[5] == esperado_i5


def test_r1_ramo_impar_i_cinco_valor_fixo():
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 17.0]


def test_r1_ramo_impar_i_sete_valor_fixo():
    assert tri(7)[7] == tri(6)[6] + tri(6)[5] + (7 + 3) / 2


# ---------------------------------------------------------------------------
# R1 — Fronteira de paridade: i pares e ímpares alternam corretamente
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("i", [2, 3])
def test_r1_fronteira_paridade_limite_inferior_do_laco(i):
    # Testa i = 2 (primeiro índice do laço, par) e i = 3 (primeiro ímpar calculado)
    assert len(tri(i)) == i + 1


def test_r1_fronteira_par_antes_de_impar_em_n_tres():
    resultado = tri(3)
    assert resultado[2] == 2.0  # par
    assert resultado[3] == 8.0  # ímpar


def test_r1_fronteira_impar_depois_de_par_em_n_cinco():
    resultado = tri(5)
    assert resultado[4] == 3.0   # par
    assert resultado[5] == 17.0  # ímpar


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno: lista; valores pares são float (divisão /)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(tri(4), list)


def test_r1_valores_pares_sao_float_por_divisao_true():
    assert isinstance(tri(4)[2], float)
    assert isinstance(tri(4)[4], float)


def test_r1_valor_caso_base_n_zero_e_inteiro():
    assert isinstance(tri(0)[0], int)


# ---------------------------------------------------------------------------
# R1 — Sequência completa de referência para n pequenos
# ---------------------------------------------------------------------------

def test_r1_sequencia_completa_n_dois():
    assert tri(2) == [1, 3, 2.0]


def test_r1_sequencia_completa_n_quatro():
    assert tri(4) == [1, 3, 2.0, 8.0, 3.0]


def test_r1_sequencia_completa_n_seis():
    assert tri(6) == [1, 3, 2.0, 8.0, 3.0, 17.0, 4.0]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: comportamento atual para negativos
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_menos_um_retorna_lista_inicial():
    # range(2, 0) é vazio: o código devolve a inicialização [1, 3]
    assert tri(-1) == [1, 3]


def test_r1_entrada_negativa_menos_dois_retorna_lista_inicial():
    assert tri(-2) == [1, 3]


# ---------------------------------------------------------------------------
# R1 — Entradas não inteiras: comportamento atual (erro de tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        tri(2.5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        tri("3")
