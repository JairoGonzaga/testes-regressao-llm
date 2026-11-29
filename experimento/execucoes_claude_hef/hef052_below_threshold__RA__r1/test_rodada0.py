import pytest

from alvo import below_threshold


# ---------------------------------------------------------------------------
# R1 — Retorna True se todos os números da lista forem menores que t.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_todos_abaixo_retorna_true():
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_um_acima_retorna_false():
    assert below_threshold([1, 20, 4, 10], 5) is False


# Caminho: laço percorre todos os elementos sem encontrar e >= t -> return True
def test_r1_todos_estritamente_menores_retorna_true():
    assert below_threshold([1, 2, 3], 4) is True


# Caminho: lista com um único elemento que satisfaz a condição
def test_r1_lista_unitaria_abaixo_retorna_true():
    assert below_threshold([0], 1) is True


# Caminho: lista com um único elemento que viola a condição
def test_r1_lista_unitaria_acima_retorna_false():
    assert below_threshold([10], 5) is False


# Caminho: laço retorna False já no primeiro elemento (início da lista)
def test_r1_primeiro_elemento_viola_retorna_false():
    assert below_threshold([10, 1, 2], 5) is False


# Caminho: laço retorna False no último elemento (fim da lista)
def test_r1_ultimo_elemento_viola_retorna_false():
    assert below_threshold([1, 2, 10], 5) is False


# Caminho: violação no meio da lista interrompe o laço
def test_r1_elemento_do_meio_viola_retorna_false():
    assert below_threshold([1, 10, 2], 5) is False


# Valor-limite: e == t deve ser considerado NÃO abaixo (e >= t -> False)
def test_r1_elemento_igual_ao_threshold_retorna_false():
    assert below_threshold([5], 5) is False


# Valor-limite: e == t - 1 é o maior valor aceito (True)
def test_r1_elemento_um_abaixo_do_threshold_retorna_true():
    assert below_threshold([4], 5) is True


# Valor-limite: e == t + 1 viola (False)
def test_r1_elemento_um_acima_do_threshold_retorna_false():
    assert below_threshold([6], 5) is False


# Valor-limite: igualdade em uma posição qualquer da lista -> False
def test_r1_igualdade_em_meio_da_lista_retorna_false():
    assert below_threshold([1, 5, 2], 5) is False


# Valor-limite: igualdade apenas no último elemento -> False
def test_r1_igualdade_no_ultimo_elemento_retorna_false():
    assert below_threshold([1, 2, 5], 5) is False


# Lista vazia: laço não executa -> return True (quantificador universal vazio)
def test_r1_lista_vazia_retorna_true():
    assert below_threshold([], 5) is True


# Lista vazia com threshold negativo ou zero: continua True
def test_r1_lista_vazia_com_threshold_zero_retorna_true():
    assert below_threshold([], 0) is True


def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -10) is True


# Números negativos na lista
def test_r1_numeros_negativos_abaixo_do_threshold_retorna_true():
    assert below_threshold([-5, -3, -1], 0) is True


def test_r1_numeros_negativos_acima_do_threshold_retorna_false():
    assert below_threshold([-5, -3, -1], -2) is False


# Threshold negativo com elementos positivos
def test_r1_threshold_negativo_com_positivos_retorna_false():
    assert below_threshold([1, 2, 3], -1) is False


# Threshold zero
def test_r1_threshold_zero_com_zero_retorna_false():
    assert below_threshold([0], 0) is False


def test_r1_threshold_zero_com_negativos_retorna_true():
    assert below_threshold([-1, -2], 0) is True


# Duplicatas na lista
def test_r1_elementos_duplicados_abaixo_retorna_true():
    assert below_threshold([2, 2, 2], 3) is True


def test_r1_elementos_duplicados_com_um_igual_retorna_false():
    assert below_threshold([2, 3, 2], 3) is False


# Ordem da lista não altera o resultado
def test_r1_ordem_decrescente_retorna_true():
    assert below_threshold([9, 5, 1], 10) is True


def test_r1_ordem_crescente_com_violacao_no_fim_retorna_false():
    assert below_threshold([1, 5, 9], 9) is False


# Valores grandes
def test_r1_valores_grandes_abaixo_retorna_true():
    assert below_threshold([10**9, 10**9 - 1], 10**9 + 1) is True


def test_r1_valores_grandes_igual_ao_threshold_retorna_false():
    assert below_threshold([10**9], 10**9) is False


# Tipo de retorno é bool (True/False exatos)
def test_r1_retorno_e_booleano_true():
    assert type(below_threshold([1], 2)) is bool


def test_r1_retorno_e_booleano_false():
    assert type(below_threshold([3], 2)) is bool


# Entradas com tipos não numéricos: o código usa >=, então comparação
# inválida levanta TypeError (comportamento atual fixado).
def test_r1_entrada_invalida_elemento_nao_comparavel_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, "a", 3], 5)


def test_r1_entrada_invalida_threshold_nao_comparavel_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], "5")


def test_r1_entrada_invalida_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, None], 5)


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(None, 5)


def test_r1_entrada_invalida_threshold_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)


# Floats misturados com inteiros são comparados normalmente
def test_r1_floats_abaixo_do_threshold_retorna_true():
    assert below_threshold([1.5, 2.25], 3) is True


def test_r1_float_igual_ao_threshold_retorna_false():
    assert below_threshold([2.0], 2) is False
