import pytest
from typing import List

from alvo import below_zero


# R1 — Saldo inicia em zero; retorna True se, em qualquer ponto, o saldo ficar < 0,
# caso contrário retorna False.


# ---------- Exemplos da docstring ----------

def test_r1_docstring_example_no_negative_balance():
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_example_balance_goes_negative():
    assert below_zero([1, 2, -4, 5]) is True


# ---------- Caminho: lista vazia (laço não executa, retorna False) ----------

def test_r1_empty_list_returns_false():
    assert below_zero([]) is False


# ---------- Caminho: saldo nunca cai abaixo de zero ----------

def test_r1_only_deposits_returns_false():
    assert below_zero([10, 20, 30]) is False


def test_r1_balance_exactly_zero_is_not_below_zero_returns_false():
    # Valor-limite: saldo == 0 não é "abaixo de zero"
    assert below_zero([5, -5]) is False


def test_r1_balance_zero_repeatedly_returns_false():
    assert below_zero([3, -3, 2, -2, 0]) is False


def test_r1_single_zero_operation_returns_false():
    assert below_zero([0]) is False


# ---------- Caminho: saldo cai para -1 (limite inferior logo abaixo de zero) ----------

def test_r1_balance_becomes_minus_one_returns_true():
    # Valor-limite: saldo == -1 já é < 0
    assert below_zero([-1]) is True


def test_r1_balance_one_below_zero_after_deposit_returns_true():
    assert below_zero([4, -5]) is True


# ---------- Caminho: retorno antecipado (negativo no meio da lista) ----------

def test_r1_early_return_negative_at_first_operation():
    assert below_zero([-10, 100, 100]) is True


def test_r1_early_return_negative_in_middle_ignores_later_ops():
    assert below_zero([1, 2, -4, 5, 100, -1000]) is True


def test_r1_negative_only_at_end_returns_true():
    assert below_zero([1, 2, 3, -7]) is True


# ---------- Caminho: saldo oscila, volta a positivo, mas passou por negativo ----------

def test_r1_balance_recovers_after_going_negative_returns_true():
    assert below_zero([-1, 5, 5]) is True


def test_r1_balance_crosses_zero_multiple_times_first_negative_triggers():
    assert below_zero([2, -3, 4, -1, 1]) is True


# ---------- Valores-limite da comparação balance < 0 ----------

def test_r1_boundary_just_above_zero_returns_false():
    # saldo = 1, nunca < 0
    assert below_zero([1]) is False


def test_r1_boundary_just_below_zero_returns_true():
    # saldo = -1, já < 0
    assert below_zero([0, -1]) is True


# ---------- Tipos de retorno ----------

def test_r1_returns_bool_type_false():
    result = below_zero([1, 2])
    assert isinstance(result, bool)
    assert result is False


def test_r1_returns_bool_type_true():
    result = below_zero([-1])
    assert isinstance(result, bool)
    assert result is True


# ---------- Entradas com valores grandes ----------

def test_r1_large_values_no_negative_returns_false():
    assert below_zero([10**9, 10**9, -10**9]) is False


def test_r1_large_values_negative_returns_true():
    assert below_zero([10**9, -10**9 - 1]) is True


# ---------- Entradas inválidas / não tratadas explicitamente ----------
# O código não valida tipos: operações não numéricas levantam TypeError
# ao somar com o inteiro 0 (ou com o saldo corrente).

def test_r1_invalid_operation_string_raises_type_error():
    with pytest.raises(TypeError):
        below_zero(["1", "2"])


def test_r1_invalid_operation_none_raises_type_error():
    with pytest.raises(TypeError):
        below_zero([1, None])


def test_r1_none_as_operations_raises_type_error():
    with pytest.raises(TypeError):
        below_zero(None)
