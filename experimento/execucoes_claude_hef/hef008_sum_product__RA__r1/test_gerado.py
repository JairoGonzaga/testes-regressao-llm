import pytest
from alvo import sum_product


# ---------------------------------------------------------------------------
# R1 — Soma vazia é 0 e produto vazio é 1; exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    assert sum_product([]) == (0, 1)


def test_r1_exemplo_da_docstring_quatro_elementos():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = sum_product([1, 2])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


# ---------------------------------------------------------------------------
# R1 — Caminho do laço: um único elemento (um passo de iteração)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_positivo():
    assert sum_product([5]) == (5, 5)


def test_r1_um_elemento_zero():
    assert sum_product([0]) == (0, 0)


def test_r1_um_elemento_negativo():
    assert sum_product([-3]) == (-3, -3)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do zero: o produto torna-se 0 quando há zero na lista
# ---------------------------------------------------------------------------

def test_r1_zero_no_inicio_zera_produto():
    assert sum_product([0, 4, 7]) == (11, 0)


def test_r1_zero_no_meio_zera_produto():
    assert sum_product([3, 0, 7]) == (10, 0)


def test_r1_zero_no_fim_zera_produto():
    assert sum_product([3, 4, 0]) == (7, 0)


def test_r1_varios_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do sinal: negativos, mistura de sinais
# ---------------------------------------------------------------------------

def test_r1_todos_negativos_produto_par_e_positivo():
    assert sum_product([-1, -2]) == (-3, 2)


def test_r1_todos_negativos_produto_impar_e_negativo():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_mistura_de_sinais_produto_negativo():
    assert sum_product([-2, 3, 4]) == (5, -24)


def test_r1_mistura_de_sinais_produto_positivo():
    assert sum_product([-2, -3, 4]) == (-1, 24)


def test_r1_soma_resulta_em_zero_com_negativos():
    assert sum_product([5, -5]) == (0, -25)


# ---------------------------------------------------------------------------
# R1 — Valores-limite de unidade: elemento neutro (1) e -1
# ---------------------------------------------------------------------------

def test_r1_uns_nao_alteram_produto():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_menos_um_inverte_sinal_do_produto():
    assert sum_product([-1, 5]) == (4, -5)


def test_r1_menos_um_duas_vezes_produto_positivo():
    assert sum_product([-1, -1]) == (-2, 1)


# ---------------------------------------------------------------------------
# R1 — Inteiros grandes (comportamento de inteiros arbitrários do Python)
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_nao_estouram():
    grande = 10**20
    assert sum_product([grande, grande]) == (2 * grande, grande * grande)


def test_r1_produto_longo_com_inteiros_grandes():
    lista = [10**6] * 5
    assert sum_product(lista) == (5 * 10**6, 10**30)


# ---------------------------------------------------------------------------
# R1 — Ordem dos elementos não altera o resultado (comutatividade observada)
# ---------------------------------------------------------------------------

def test_r1_ordem_nao_altera_resultado():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código não valida tipos; comportamento atual
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_elemento_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


def test_r1_float_é_aceito_e_propagado():
    assert sum_product([1.5, 2.0]) == (3.5, 3.0)
