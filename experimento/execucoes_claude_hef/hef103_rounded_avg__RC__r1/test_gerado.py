import pytest
from alvo import rounded_avg


# R1 — média dos inteiros de n até m (inclusive), arredondada e convertida para binário.
# Caminho: m < n  -> retorna -1

def test_r1_exemplo_1_5_retorna_0b11():
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_20_retorna_0b1111():
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_intervalo_de_um_elemento_n_igual_m():
    # média de um único inteiro é o próprio inteiro
    assert rounded_avg(5, 5) == "0b101"


def test_r1_intervalo_de_um_elemento_zero_nao_positivo_no_limite():
    # n = m = 1 é o menor valor positivo permitido
    assert rounded_avg(1, 1) == "0b1"


def test_r1_intervalo_de_dois_elementos_media_inteira():
    # média de 1 e 2 é 1.5 -> round(1.5) == 2 (banker's rounding)
    assert rounded_avg(1, 2) == "0b10"


def test_r1_intervalo_de_dois_elementos_media_inteira_par():
    # média de 2 e 3 é 2.5 -> round(2.5) == 2 (arredondamento para par)
    assert rounded_avg(2, 3) == "0b10"


def test_r1_intervalo_de_dois_elementos_media_inteira_impar():
    # média de 3 e 4 é 3.5 -> round(3.5) == 4
    assert rounded_avg(3, 4) == "0b100"


def test_r1_media_exatamente_inteira_sem_arredondamento():
    # média de 1..3 é 2.0
    assert rounded_avg(1, 3) == "0b10"


def test_r1_media_arredondada_para_baixo():
    # média de 1..4 é 2.5 -> round(2.5) == 2
    assert rounded_avg(1, 4) == "0b10"


def test_r1_media_arredondada_para_cima():
    # média de 1..6 é 3.5 -> round(3.5) == 4
    assert rounded_avg(1, 6) == "0b100"


def test_r1_resultado_retorna_string_binaria_com_prefixo():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_resultado_grande_intervalo():
    # média de 1..100 é 50.5 -> round(50.5) == 50
    assert rounded_avg(1, 100) == bin(50)


def test_r1_resultado_intervalo_grande_deslocado():
    # média de 100..200 é 150.0
    assert rounded_avg(100, 200) == bin(150)


# R1 — caminho m < n: retorna -1 (limite: m logo abaixo de n)

def test_r1_m_menor_que_n_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r1_m_uma_unidade_menor_que_n_retorna_menos_um():
    # limite do lado m < n
    assert rounded_avg(5, 4) == -1


def test_r1_m_muito_menor_que_n_retorna_menos_um():
    assert rounded_avg(100, 1) == -1


# R1 — limite de igualdade m == n (fronteira entre os dois ramos)

def test_r1_limite_m_igual_n_nao_retorna_menos_um():
    # m == n não satisfaz m < n, portanto calcula a média
    assert rounded_avg(7, 7) != -1
    assert rounded_avg(7, 7) == "0b111"


def test_r1_limite_m_igual_n_um():
    assert rounded_avg(1, 1) == "0b1"


# Entradas com zero e negativos: o código não as trata explicitamente.
# Os valores abaixo são os que o código atual devolve.

def test_r1_n_zero_intervalo_valido():
    # média de 0..2 é 1.0
    assert rounded_avg(0, 2) == "0b1"


def test_r1_n_zero_m_zero():
    # média de 0..0 é 0.0 -> bin(0)
    assert rounded_avg(0, 0) == "0b0"


def test_r1_n_negativo_intervalo_simetrico():
    # média de -2..2 é 0.0
    assert rounded_avg(-2, 2) == "0b0"


def test_r1_n_negativo_m_menor_retorna_menos_um():
    assert rounded_avg(-1, -5) == -1
