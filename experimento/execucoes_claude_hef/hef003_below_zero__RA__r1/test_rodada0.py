import pytest
from typing import List

from alvo import below_zero


# ---------------------------------------------------------------------------
# R1 — Detectar se o saldo, partindo de zero, fica abaixo de zero em algum
#      ponto da sequência de operações. Retorna True nesse caso, False caso
#      contrário.
# ---------------------------------------------------------------------------


# Exemplos da docstring
def test_r1_exemplo_docstring_sem_saldo_negativo():
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    assert below_zero([1, 2, -4, 5]) is True


# Lista vazia: saldo nunca sai de zero, laço não executa
def test_r1_lista_vazia_retorna_false():
    assert below_zero([]) is False


# Caminho em que o laço termina sem nunca entrar no if (retorno final False)
def test_r1_apenas_depositos_positivos_retorna_false():
    assert below_zero([10, 20, 30]) is False


def test_r1_apenas_zeros_retorna_false():
    assert below_zero([0, 0, 0]) is False


# Valor-limite: saldo exatamente zero NÃO é "abaixo de zero" (comparação é <)
def test_r1_saldo_exatamente_zero_retorna_false():
    assert below_zero([5, -5]) is False


def test_r1_saldo_zero_repetido_nao_dispara():
    assert below_zero([1, -1, 2, -2, 3, -3]) is False


# Valor-limite: saldo -1 é o primeiro valor abaixo de zero (lado inferior)
def test_r1_saldo_menos_um_retorna_true():
    assert below_zero([-1]) is True


def test_r1_saldo_um_abaixo_do_zero_apos_depositos_retorna_true():
    assert below_zero([1, 2, -4]) is True


# Saldo negativo apenas no último passo
def test_r1_negativo_no_ultimo_elemento_retorna_true():
    assert below_zero([1, 2, 3, -7]) is True


# Saldo negativo no primeiro passo (retorno antecipado, sem processar o resto)
def test_r1_negativo_no_primeiro_elemento_retorna_true():
    assert below_zero([-5, 100, 100]) is True


# Retorno antecipado: após cruzar abaixo de zero, o resultado é True
# mesmo que o saldo volte a ficar positivo depois
def test_r1_recupera_saldo_depois_mas_retorna_true():
    assert below_zero([-1, 10, 10]) is True


def test_r1_negativo_no_meio_com_recuperacao_retorna_true():
    assert below_zero([3, -5, 10, -1]) is True


# Saldo que atinge zero e depois cai abaixo dele
def test_r1_chega_a_zero_e_depois_fica_negativo_retorna_true():
    assert below_zero([4, -4, -1]) is True


# Valores grandes
def test_r1_valores_grandes_sem_negativo_retorna_false():
    assert below_zero([10**9, 10**9, -(10**9)]) is False


def test_r1_valores_grandes_com_negativo_retorna_true():
    assert below_zero([10**9, -(2 * 10**9)]) is True


# Tipo de retorno deve ser bool estrito
def test_r1_retorno_e_bool_quando_falso():
    assert type(below_zero([1, 2])) is bool


def test_r1_retorno_e_bool_quando_verdadeiro():
    assert type(below_zero([-1])) is bool


# Entradas inválidas: o código atual não valida tipos. Com lista de inteiros
# funciona; com tipos não numéricos a operação "+=" levanta TypeError.
def test_r1_entrada_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(["1", "2"])


def test_r1_entrada_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero([1, None, 2])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(5)


# Aceita qualquer iterável que produza inteiros (comportamento atual de laço for)
def test_r1_aceita_tupla_de_inteiros():
    assert below_zero((1, -2)) is True


def test_r1_aceita_gerador_de_inteiros():
    assert below_zero(x for x in [1, 2, 3]) is False
