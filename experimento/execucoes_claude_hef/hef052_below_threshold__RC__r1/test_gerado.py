"""Testes de regressão para below_threshold.

Fixam o comportamento atual da função. Qualquer mudança que altere
o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import below_threshold


# R1 — Retorna True se todos os números da lista forem menores que t.

def test_r1_exemplo_docstring_true():
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_false():
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_lista_vazia_retorna_true():
    # Nenhum elemento viola a condição: vacuamente verdadeiro.
    assert below_threshold([], 0) is True


def test_r1_lista_vazia_com_t_negativo_retorna_true():
    assert below_threshold([], -100) is True


def test_r1_um_elemento_menor_que_t_retorna_true():
    assert below_threshold([3], 4) is True


def test_r1_um_elemento_igual_a_t_retorna_false():
    # Limite: e == t deve falhar, pois a condição é e < t.
    assert below_threshold([4], 4) is False


def test_r1_um_elemento_maior_que_t_retorna_false():
    assert below_threshold([5], 4) is False


# Limite do operador >= (e >= t): valores imediatamente abaixo e acima de t.

def test_r1_limite_elemento_um_abaixo_de_t_retorna_true():
    assert below_threshold([9], 10) is True


def test_r1_limite_elemento_um_acima_de_t_retorna_false():
    assert below_threshold([11], 10) is False


def test_r1_limite_elemento_igual_a_t_retorna_false():
    assert below_threshold([10], 10) is False


def test_r1_limite_todos_menores_exceto_ultimo_igual_retorna_false():
    assert below_threshold([1, 2, 3, 10], 10) is False


def test_r1_limite_primeiro_igual_a_t_retorna_false():
    assert below_threshold([10, 1, 2, 3], 10) is False


def test_r1_limite_todos_abaixo_de_t_retorna_true():
    assert below_threshold([1, 2, 3, 9], 10) is True


# R1 — Caminho do laço: a primeira violação interrompe a iteração.

def test_r1_violacao_no_meio_retorna_false():
    assert below_threshold([1, 2, 50, 3, 4], 10) is False


def test_r1_violacao_no_inicio_retorna_false():
    assert below_threshold([50, 1, 2], 10) is False


def test_r1_multiplas_violacoes_retorna_false():
    assert below_threshold([20, 30, 40], 10) is False


# R1 — Valores negativos e zero.

def test_r1_negativos_todos_abaixo_de_zero_retorna_true():
    assert below_threshold([-5, -3, -10], 0) is True


def test_r1_negativos_com_violacao_retorna_false():
    assert below_threshold([-5, 0, -10], 0) is False


def test_r1_zero_com_t_zero_retorna_false():
    assert below_threshold([0], 0) is False


def test_r1_zero_com_t_positivo_retorna_true():
    assert below_threshold([0], 1) is True


def test_r1_t_negativo_com_elementos_positivos_retorna_false():
    assert below_threshold([1, 2, 3], -1) is False


def test_r1_t_negativo_com_elementos_menores_retorna_true():
    assert below_threshold([-10, -20], -5) is True


# R1 — Valores grandes e entradas de tipos não numéricos presentes na assinatura.

def test_r1_inteiros_grandes_retorna_true():
    assert below_threshold([10**12, 10**12 + 1], 10**13) is True


def test_r1_inteiros_grandes_com_violacao_retorna_false():
    assert below_threshold([10**13], 10**12) is False


def test_r1_lista_com_duplicatas_abaixo_retorna_true():
    assert below_threshold([2, 2, 2], 3) is True


def test_r1_lista_com_duplicatas_igual_retorna_false():
    assert below_threshold([2, 3, 3], 3) is False


# R1 — Entradas inválidas: o código não as trata explicitamente.
# Fixamos o comportamento atual (levantamento de exceção pelo Python).

def test_r1_t_none_com_lista_nao_vazia_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)


def test_r1_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(None, 5)


def test_r1_elemento_nao_comparavel_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, "a"], 5)


def test_r1_lista_vazia_com_t_none_retorna_true():
    # Sem iteração, t nunca é comparado: não há erro.
    assert below_threshold([], None) is True
