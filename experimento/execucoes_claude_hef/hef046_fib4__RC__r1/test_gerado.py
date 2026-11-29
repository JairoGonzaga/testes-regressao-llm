import pytest

from alvo import fib4


# ---------------------------------------------------------------------------
# R1 — Valores base da sequência (n < 4): caminho do `if n < 4: return results[n]`
# ---------------------------------------------------------------------------

def test_r1_fib4_n0_retorna_0():
    assert fib4(0) == 0


def test_r1_fib4_n1_retorna_0():
    assert fib4(1) == 0


def test_r1_fib4_n2_retorna_2():
    assert fib4(2) == 2


def test_r1_fib4_n3_retorna_0():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 — Valores-limite do if n < 4 (último índice dentro e primeiro fora do ramo)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n3_usa_ramo_de_lista_base():
    # n = 3 é o último valor que satisfaz `n < 4`
    assert fib4(3) == 0


def test_r1_limite_superior_n4_usa_laco():
    # n = 4 é o primeiro valor que NÃO satisfaz `n < 4` e entra no laço
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 — Caminho do laço (n >= 4): cálculo iterativo com janela de 4 elementos
# ---------------------------------------------------------------------------

def test_r1_fib4_n4_laco_executa_uma_vez():
    # 0 + 0 + 2 + 0 = 2
    assert fib4(4) == 2


def test_r1_fib4_n5_exemplo_da_docstring():
    assert fib4(5) == 4


def test_r1_fib4_n6_exemplo_da_docstring():
    assert fib4(6) == 8


def test_r1_fib4_n7_exemplo_da_docstring():
    assert fib4(7) == 14


def test_r1_fib4_n8_sequencia_continua():
    # 4 + 8 + 14 + 0... conforme recorrência fib4(n) = soma dos 4 anteriores
    # fib4(8) = fib4(7)+fib4(6)+fib4(5)+fib4(4) = 14+8+4+2 = 28
    assert fib4(8) == 28


def test_r1_fib4_n9_sequencia_continua():
    # fib4(9) = 28+14+8+4 = 54
    assert fib4(9) == 54


def test_r1_fib4_n10_sequencia_continua():
    # fib4(10) = 54+28+14+8 = 104
    assert fib4(10) == 104


def test_r1_fib4_n11_sequencia_continua():
    # fib4(11) = 104+54+28+14 = 200
    assert fib4(11) == 200


def test_r1_fib4_n12_sequencia_continua():
    # fib4(12) = 200+104+54+28 = 386
    assert fib4(12) == 386


def test_r1_fib4_n20_valor_grande_fixado():
    esperado = [0, 0, 2, 0]
    for i in range(4, 21):
        esperado.append(esperado[i - 1] + esperado[i - 2] + esperado[i - 3] + esperado[i - 4])
    assert fib4(20) == esperado[20]


def test_r1_fib4_n30_valor_grande_fixado():
    esperado = [0, 0, 2, 0]
    for i in range(4, 31):
        esperado.append(esperado[i - 1] + esperado[i - 2] + esperado[i - 3] + esperado[i - 4])
    assert fib4(30) == esperado[30]


def test_r1_fib4_retorno_e_inteiro():
    assert isinstance(fib4(10), int)


def test_r1_fib4_chamadas_repetidas_sao_deterministicas():
    assert [fib4(n) for n in range(10)] == [fib4(n) for n in range(10)]


def test_r1_fib4_nao_depende_de_estado_entre_chamadas():
    primeiro = fib4(15)
    fib4(3)
    fib4(25)
    assert fib4(15) == primeiro


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------



def test_r1_fib4_n_negativo_fora_da_janela_levanta_indexerror():
    # n = -5 está fora de results[-4..-1]
    with pytest.raises(IndexError):
        fib4(-5)


def test_r1_fib4_n_float_levanta_typeerror():
    # range() não aceita float; o laço é alcançado para n >= 4
    with pytest.raises(TypeError):
        fib4(5.0)


def test_r1_fib4_n_float_na_lista_base_levanta_typeerror():
    # results[n] com float também levanta TypeError
    with pytest.raises(TypeError):
        fib4(2.0)


def test_r1_fib4_n_none_levanta_typeerror():
    with pytest.raises(TypeError):
        fib4(None)


def test_r1_fib4_n_string_levanta_typeerror():
    with pytest.raises(TypeError):
        fib4("5")
