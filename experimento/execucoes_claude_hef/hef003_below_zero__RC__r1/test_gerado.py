import pytest
from alvo import below_zero


# R1 — Saldo começa em zero; retorna True assim que o saldo fica abaixo de zero,
#      caso contrário retorna False.


# ---------- Exemplos da docstring ----------

def test_r1_docstring_exemplo_sem_negativo_retorna_false():
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_exemplo_com_negativo_retorna_true():
    assert below_zero([1, 2, -4, 5]) is True


# ---------- Entradas vazias / saldo inicial ----------

def test_r1_lista_vazia_retorna_false():
    assert below_zero([]) is False


def test_r1_lista_com_zero_retorna_false():
    assert below_zero([0]) is False


def test_r1_lista_so_zeros_retorna_false():
    assert below_zero([0, 0, 0]) is False


# ---------- Valores-limite do saldo (balance < 0) ----------

def test_r1_saldo_exatamente_zero_nao_e_negativo_retorna_false():
    # saldo passa por 0 exatamente: 1 + (-1) == 0, não é < 0
    assert below_zero([1, -1]) is False


def test_r1_saldo_um_abaixo_de_zero_retorna_true():
    # saldo chega a -1, que é < 0
    assert below_zero([-1]) is True


def test_r1_saldo_zero_depois_negativo_retorna_true():
    assert below_zero([5, -5, -1]) is True


def test_r1_saldo_positivo_no_limite_do_zero_retorna_false():
    assert below_zero([3, -2, -1]) is False


# ---------- Primeiro operação já negativa ----------

def test_r1_primeira_operacao_negativa_retorna_true():
    assert below_zero([-10]) is True


def test_r1_primeira_operacao_negativa_com_restante_positivo_retorna_true():
    assert below_zero([-1, 100, 100]) is True


# ---------- Retorno antecipado (return True no meio do laço) ----------

def test_r1_retorna_true_na_primeira_queda_ignorando_operacoes_seguintes():
    # cai abaixo de zero na 2ª operação; o restante não deveria alterar o resultado
    assert below_zero([1, -2, 10, 10, 10]) is True




def test_r1_recuperacao_apos_queda_ainda_retorna_true():
    # o saldo cai abaixo de zero e depois se recupera; a função já retornou True
    assert below_zero([-1, 5, 5]) is True


# ---------- Sem queda abaixo de zero em listas longas ----------

def test_r1_muitos_depositos_sem_saques_retorna_false():
    assert below_zero([1] * 100) is False


def test_r1_saques_que_levam_exatamente_a_zero_retorna_false():
    assert below_zero([10, -4, -3, -3]) is False


def test_r1_saque_que_ultrapassa_zero_em_um_centavo_retorna_true():
    assert below_zero([10, -4, -3, -4]) is True


# ---------- Tipos de retorno ----------

def test_r1_retorno_e_booleano_verdadeiro():
    assert type(below_zero([-1])) is bool


def test_r1_retorno_e_booleano_falso():
    assert type(below_zero([1])) is bool


# ---------- Entradas inválidas (comportamento atual não valida) ----------

def test_r1_entrada_nao_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        below_zero(None)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        below_zero([1, "2", 3])
