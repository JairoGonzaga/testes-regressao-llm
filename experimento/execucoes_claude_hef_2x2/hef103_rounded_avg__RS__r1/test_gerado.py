import pytest
from alvo import rounded_avg


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_5_retorna_0b11():
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_7_5_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r1_exemplo_10_20_retorna_0b1111():
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    assert rounded_avg(20, 33) == "0b11010"


# ---------------------------------------------------------------------------
# R1 - Ramo "n > m" (if m < n: return -1)
# ---------------------------------------------------------------------------

def test_r1_n_maior_que_m_retorna_menos_um():
    assert rounded_avg(10, 5) == -1


def test_r1_n_maior_que_m_por_um_retorna_menos_um():
    # Limite: m == n - 1 -> m < n é verdadeiro
    assert rounded_avg(5, 4) == -1


def test_r1_n_maior_que_m_com_valores_grandes_retorna_menos_um():
    assert rounded_avg(1000, 999) == -1


# ---------------------------------------------------------------------------
# R1 - Limite do if: n == m (m < n é falso -> segue o cálculo)
# ---------------------------------------------------------------------------

def test_r1_n_igual_m_nao_retorna_menos_um():
    assert rounded_avg(5, 5) != -1


def test_r1_n_igual_m_retorna_o_proprio_valor_em_binario():
    # média de [5..5] = 5 -> bin(5)
    assert rounded_avg(5, 5) == "0b101"


def test_r1_n_igual_m_igual_a_um():
    assert rounded_avg(1, 1) == "0b1"


def test_r1_n_igual_m_zero():
    # Entrada fora do domínio especificado (inteiros positivos), mas o código
    # atual trata: média de [0..0] = 0 -> bin(0)
    assert rounded_avg(0, 0) == "0b0"


# ---------------------------------------------------------------------------
# R1 - Laço de soma e divisão (caminho normal)
# ---------------------------------------------------------------------------

def test_r1_intervalo_de_dois_elementos():
    # média de [1,2] = 1.5 -> round(1.5) = 2 (banker's rounding) -> "0b10"
    assert rounded_avg(1, 2) == "0b10"


def test_r1_intervalo_de_tres_elementos():
    # média de [1,2,3] = 2 -> "0b10"
    assert rounded_avg(1, 3) == "0b10"


def test_r1_intervalo_com_um_elemento_via_n_igual_m_grande():
    assert rounded_avg(100, 100) == bin(100)


# ---------------------------------------------------------------------------
# R1 - round() com empate (comportamento de arredondamento para par)
# ---------------------------------------------------------------------------

def test_r1_arredondamento_empate_para_cima_quando_par():
    # média de [2,3] = 2.5 -> round(2.5) = 2 (par mais próximo) -> "0b10"
    assert rounded_avg(2, 3) == "0b10"


def test_r1_arredondamento_empate_para_cima_quando_impar():
    # média de [3,4] = 3.5 -> round(3.5) = 4 -> "0b100"
    assert rounded_avg(3, 4) == "0b100"


def test_r1_arredondamento_nao_empate_para_baixo():
    # média de [1,3] = 2.0 exato -> "0b10"; média de [1,4] = 2.5 -> round = 2
    assert rounded_avg(1, 4) == "0b10"


def test_r1_arredondamento_para_cima_sem_empate():
    # média de [1,5]=3.0 ; média de [4,6]=5.0 ; média de [2,5]=3.5 -> round=4
    assert rounded_avg(2, 5) == "0b100"


# ---------------------------------------------------------------------------
# R1 - Formato de saída (string binária com prefixo "0b")
# ---------------------------------------------------------------------------

def test_r1_saida_e_string_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_saida_para_resultado_zero():
    # Limite inferior do resultado binário
    assert rounded_avg(0, 0) == "0b0"


def test_r1_saida_para_potencia_de_dois():
    # média de [1..3] = 2 -> "0b10"
    assert rounded_avg(1, 3) == "0b10"


def test_r1_saida_para_valores_grandes():
    # média de [1..100] = 50.5 -> round(50.5) = 50 (par) -> bin(50)
    assert rounded_avg(1, 100) == bin(50)


# ---------------------------------------------------------------------------
# R1 - Valores limite de entrada
# ---------------------------------------------------------------------------

def test_r1_limite_n_um_m_um():
    assert rounded_avg(1, 1) == "0b1"


def test_r1_limite_entrada_grande_intervalo():
    # média de [1..1000] = 500.5 -> round = 500 (par) -> bin(500)
    assert rounded_avg(1, 1000) == bin(500)


def test_r1_intervalo_deslocado():
    # média de [20..33] = 26.5 -> round = 26 (par) -> "0b11010"
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_intervalo_de_diferenca_par():
    # média de [10..20] = 15 -> "0b1111"
    assert rounded_avg(10, 20) == "0b1111"
