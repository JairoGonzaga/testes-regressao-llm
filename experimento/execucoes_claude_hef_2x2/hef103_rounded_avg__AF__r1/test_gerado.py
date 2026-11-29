import pytest
from alvo import rounded_avg


# R1 — média dos inteiros de n a m (inclusive), arredondada ao inteiro mais
# próximo e convertida para binário no formato "0b...".
# Se n > m, retorna -1.


def test_r1_exemplo_1_5():
    # média de 1..5 = 3 -> "0b11"
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_20():
    # média de 10..20 = 15 -> "0b1111"
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33():
    # média de 20..33 = 26.5 -> arredonda para 26 (ou 27) -> "0b11010" (26)
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_n_maior_que_m_retorna_menos_um():
    # n > m -> -1
    assert rounded_avg(7, 5) == -1


def test_r1_n_igual_a_m_retorna_o_proprio_valor():
    # média de um único inteiro é o próprio inteiro
    assert rounded_avg(5, 5) == bin(5)


def test_r1_n_igual_a_m_um():
    # fronteira inferior: n = m = 1 -> "0b1"
    assert rounded_avg(1, 1) == "0b1"


def test_r1_resultado_e_string_binaria_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_resultado_inteiro_sem_arredondamento_necessario():
    # média de 1..3 = 2 -> "0b10"
    assert rounded_avg(1, 3) == "0b10"


def test_r1_arredondamento_para_baixo_quando_media_fracionaria_pequena():
    # média de 1..4 = 2.5 -> arredondamento (banker's/half-even -> 2) -> "0b10"
    assert rounded_avg(1, 4) == "0b10"


def test_r1_media_grande_intervalo():
    # média de 1..100 = 50.5 -> arredonda para 50 ou 51 -> valor binário correspondente
    assert rounded_avg(1, 100) in ("0b110010", "0b110011")


def test_r1_n_maior_que_m_com_valores_grandes():
    assert rounded_avg(100, 50) == -1
