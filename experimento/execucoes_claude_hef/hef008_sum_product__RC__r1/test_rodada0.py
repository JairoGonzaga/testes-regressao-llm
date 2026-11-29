import pytest
from alvo import sum_product


# R1 — Lista vazia: soma 0 e produto 1 (identidades neutras)
def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    assert sum_product([]) == (0, 1)


# R1 — Exemplo da docstring
def test_r1_exemplo_docstring_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Retorno é uma tupla com exatamente dois elementos
def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = sum_product([1, 2])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


# R1 — Elemento único: soma e produto são o próprio valor
def test_r1_elemento_unico_positivo():
    assert sum_product([5]) == (5, 5)


def test_r1_elemento_unico_negativo():
    assert sum_product([-7]) == (-7, -7)


def test_r1_elemento_unico_zero():
    assert sum_product([0]) == (0, 0)


# R1 — Zero na lista zera o produto, mas não afeta a soma
def test_r1_zero_no_inicio_zera_produto():
    assert sum_product([0, 3, 4]) == (7, 0)


def test_r1_zero_no_meio_zera_produto():
    assert sum_product([2, 0, 5]) == (7, 0)


def test_r1_zero_no_fim_zera_produto():
    assert sum_product([2, 5, 0]) == (7, 0)


def test_r1_todos_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


# R1 — Números negativos: soma e produto com sinais corretos
def test_r1_todos_negativos_produto_sinal_alternado_por_quantidade_impar():
    # três negativos -> produto negativo
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_todos_negativos_produto_positivo_por_quantidade_par():
    # dois negativos -> produto positivo
    assert sum_product([-1, -2]) == (-3, 2)


def test_r1_mistura_positivos_e_negativos():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_r1_um_negativo_entre_positivos():
    assert sum_product([3, -2, 5]) == (6, -30)


# R1 — Valores-limite de 1 (elemento neutro do produto)
def test_r1_uns_nao_alteram_produto():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_um_com_outro_valor():
    assert sum_product([1, 7]) == (8, 7)


# R1 — Valores-limite de -1 (inverso aditivo/multiplicativo de 1)
def test_r1_menos_um_isolado():
    assert sum_product([-1]) == (-1, -1)


def test_r1_menos_um_par_produto_um():
    assert sum_product([-1, -1]) == (-2, 1)


def test_r1_menos_um_impar_produto_menos_um():
    assert sum_product([-1, -1, -1]) == (-3, -1)


# R1 — Lista com repetições
def test_r1_elementos_repetidos():
    assert sum_product([2, 2, 2]) == (6, 8)


# R1 — Ordem não altera o resultado (soma e produto são comutativos)
def test_r1_ordem_nao_altera_resultado():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Inteiros grandes (sem overflow em Python)
def test_r1_inteiros_grandes():
    grande = 10**18
    assert sum_product([grande, grande]) == (2 * grande, grande * grande)


# R1 — Lista não é modificada pela função
def test_r1_entrada_nao_e_mutada():
    entrada = [1, 2, 3, 4]
    sum_product(entrada)
    assert entrada == [1, 2, 3, 4]


# Entradas inválidas: o código atual não valida tipos. Fixa o comportamento atual
# com a exceção que o Python levanta naturalmente.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None, 3])
