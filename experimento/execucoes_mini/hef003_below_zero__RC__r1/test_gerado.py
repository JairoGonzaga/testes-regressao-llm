import pytest
from typing import List

from alvo import below_zero


# R1 — Detectar se o saldo, em algum ponto, fica abaixo de zero.
# Saldo inicial = 0. Retorna True no primeiro instante em que saldo < 0,
# caso contrário retorna False.


# ---------- Exemplos da docstring ----------

def test_r1_docstring_exemplo_sem_negativo_retorna_false():
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_exemplo_com_negativo_retorna_true():
    assert below_zero([1, 2, -4, 5]) is True


# ---------- Lista vazia / saldo inicial ----------

def test_r1_lista_vazia_retorna_false():
    assert below_zero([]) is False


def test_r1_saldo_inicial_zero_nao_e_negativo():
    # Saldo começa em 0; zero não é "abaixo de zero".
    assert below_zero([0]) is False


def test_r1_primeira_operacao_negativa_retorna_true():
    assert below_zero([-1]) is True


# ---------- Valores-limite do comparador (balance < 0) ----------

def test_r1_saldo_exatamente_zero_apos_operacoes_retorna_false():
    # Saldo chega a exatamente 0 (limite): não deve disparar.
    assert below_zero([5, -5]) is False


def test_r1_saldo_um_abaixo_de_zero_retorna_true():
    # Saldo chega a -1 (limite inferior): deve disparar.
    assert below_zero([5, -6]) is True


def test_r1_saldo_um_acima_de_zero_retorna_false():
    assert below_zero([5, -4]) is False


def test_r1_saldo_zero_seguido_de_negativo_retorna_true():
    assert below_zero([3, -3, -1]) is True


# ---------- Caminho de retorno antecipado ----------

def test_r1_retorna_true_no_primeiro_instante_negativo_ignorando_resto():
    # Após ficar negativo, operações seguintes (inclusive positivas) não
    # alteram o resultado: a função já retornou True.
    assert below_zero([-1, 100, 100, 100]) is True


def test_r1_negativo_no_meio_da_lista_retorna_true():
    assert below_zero([10, -5, -6, 20]) is True


def test_r1_negativo_no_fim_da_lista_retorna_true():
    assert below_zero([1, 2, 3, -7]) is True


# ---------- Laço sem disparo (percorre toda a lista) ----------

def test_r1_todas_operacoes_positivas_retorna_false():
    assert below_zero([1, 2, 3, 4, 5]) is False


def test_r1_saldo_sempre_nao_negativo_retorna_false():
    assert below_zero([2, -1, 3, -4, 5]) is False


def test_r1_saldo_fica_em_zero_repetidamente_retorna_false():
    assert below_zero([1, -1, 1, -1, 1, -1]) is False


# ---------- Valores grandes e entradas mistas ----------

def test_r1_valores_grandes_sem_negativo_retorna_false():
    assert below_zero([10**9, 10**9, -10**9]) is False


def test_r1_valores_grandes_com_negativo_retorna_true():
    assert below_zero([10**9, -10**9 - 1]) is True


def test_r1_apenas_zeros_retorna_false():
    assert below_zero([0, 0, 0]) is False


# ---------- Entradas inválidas ----------
# O código atual não valida tipos: a soma/comparação é feita diretamente.
# Tipos não numéricos levantam TypeError durante a operação de soma.

def test_r1_entrada_nao_lista_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero([1, "2", 3])
