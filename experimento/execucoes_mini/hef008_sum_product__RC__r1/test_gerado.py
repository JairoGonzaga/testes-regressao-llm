import pytest
from alvo import sum_product


# ---------------------------------------------------------------------------
# R1 — Comportamento descrito na docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    # Exemplo da docstring: sum_product([]) == (0, 1)
    assert sum_product([]) == (0, 1)


def test_r1_exemplo_da_docstring_1_2_3_4():
    # Exemplo da docstring: sum_product([1, 2, 3, 4]) == (10, 24)
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = sum_product([1, 2])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_retorno_contem_soma_primeiro_e_produto_depois():
    soma, produto = sum_product([2, 5])
    assert soma == 7
    assert produto == 10


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço (for n in numbers)
# ---------------------------------------------------------------------------

def test_r1_laco_nao_executa_para_lista_vazia():
    # Caminho em que o corpo do laço nunca roda: valores iniciais são retornados
    assert sum_product([]) == (0, 1)


def test_r1_laco_executa_uma_vez_com_um_elemento():
    assert sum_product([7]) == (7, 7)


def test_r1_laco_executa_varias_vezes():
    assert sum_product([1, 2, 3]) == (6, 6)


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos
# ---------------------------------------------------------------------------

def test_r1_elemento_zero_anula_produto():
    assert sum_product([5, 0, 3]) == (8, 0)


def test_r1_apenas_zero():
    assert sum_product([0]) == (0, 0)


def test_r1_apenas_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_r1_um_como_elemento_nao_altera_produto():
    assert sum_product([1]) == (1, 1)
    assert sum_product([1, 4]) == (5, 4)


def test_r1_negativo_unico():
    assert sum_product([-3]) == (-3, -3)


def test_r1_dois_negativos_produto_positivo():
    assert sum_product([-2, -3]) == (-5, 6)


def test_r1_negativo_e_positivo_produto_negativo():
    assert sum_product([-2, 3]) == (1, -6)


def test_r1_soma_resultando_em_zero_com_produto_nao_nulo():
    assert sum_product([3, -3]) == (0, -9)


def test_r1_lista_com_mistura_de_sinais():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_r1_valores_grandes_inteiros():
    assert sum_product([10**6, 10**6]) == (2 * 10**6, 10**12)


def test_r1_produto_de_muitos_elementos():
    assert sum_product([2, 2, 2, 2, 2]) == (10, 32)


def test_r1_elementos_repetidos():
    assert sum_product([4, 4, 4]) == (12, 64)


def test_r1_ordem_nao_afeta_resultado():
    assert sum_product([1, 2, 3, 4]) == sum_product([4, 3, 2, 1])


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # Iterar sobre None levanta TypeError no código atual
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    # Soma de int com str levanta TypeError
    with pytest.raises(TypeError):
        sum_product([1, "2"])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None])


def test_r1_entrada_escalar_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(5)
