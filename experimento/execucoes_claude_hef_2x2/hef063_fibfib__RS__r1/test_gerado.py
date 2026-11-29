import pytest

from alvo import fibfib


# R1 — Casos base da sequência
def test_r1_caso_base_n_zero_retorna_zero():
    assert fibfib(0) == 0


def test_r1_caso_base_n_um_retorna_zero():
    assert fibfib(1) == 0


def test_r1_caso_base_n_dois_retorna_um():
    assert fibfib(2) == 1


# R1 — Primeiros termos da recorrência (valores de referência da docstring e derivados)
def test_r1_recorrencia_n_tres_retorna_um():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_recorrencia_n_quatro_retorna_dois():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


def test_r1_exemplo_docstring_n_cinco_retorna_quatro():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_n_oito_retorna_vinte_e_quatro():
    assert fibfib(8) == 24


def test_r1_sequencia_completa_primeiros_termos():
    esperado = [0, 0, 1, 1, 2, 4, 7, 13, 24, 44, 81]
    assert [fibfib(n) for n in range(len(esperado))] == esperado


# R1 — Valores-limite maiores (fixam o comportamento para entradas mais altas)
def test_r1_valor_n_dez():
    assert fibfib(10) == 81


def test_r1_valor_n_doze():
    assert fibfib(12) == 274


def test_r1_valor_n_quinze():
    assert fibfib(15) == 1705


# R1 — Verificação da própria recorrência para vários n
@pytest.mark.parametrize("n", list(range(3, 15)))
def test_r1_satisfaz_recorrencia_tribonacci(n):
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)


# R1 — Ramos de comparação: lado "menor que" do limite dos casos base
# O código não trata valores negativos explicitamente; a recursão não tem
# caso base para n < 0 e leva a RecursionError. Fixamos esse comportamento atual.
def test_r1_entrada_negativa_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-1)


# R1 — Entradas inválidas: tipo não inteiro
# O código não valida tipo; floats com valor de base também funcionam por igualdade.
def test_r1_float_com_valor_inteiro_zero_retorna_zero():
    assert fibfib(0.0) == 0


def test_r1_float_com_valor_inteiro_dois_retorna_um():
    assert fibfib(2.0) == 1


def test_r1_float_nao_inteiro_levanta_recursion_error():
    # 2.5 nunca é igual a 0, 1 ou 2; a recursão nunca atinge um caso base.
    with pytest.raises(RecursionError):
        fibfib(2.5)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        fibfib(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        fibfib("5")
