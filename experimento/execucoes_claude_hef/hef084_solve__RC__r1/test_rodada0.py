import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, convertida para binário (string sem prefixo "0b")

# --- Exemplos da docstring ---

def test_r1_exemplo_n_1000_soma_1_resulta_1():
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_soma_6_resulta_110():
    assert solve(150) == "110"


def test_r1_exemplo_n_147_soma_12_resulta_1100():
    assert solve(147) == "1100"


# --- Caminho de N == 0 (única entrada que gera a string "0" em str(N)) ---

def test_r1_zero_resulta_0():
    # bin(0) == '0b0' -> [2:] == '0'
    assert solve(0) == "0"


# --- Limites inferiores e superiores do domínio (0 ≤ N ≤ 10000) ---

def test_r1_limite_inferior_n_0():
    assert solve(0) == "0"


def test_r1_limite_inferior_n_1():
    assert solve(1) == "1"


def test_r1_limite_superior_n_10000():
    # soma dos dígitos = 1 -> "1"
    assert solve(10000) == "1"


def test_r1_limite_superior_menos_1_n_9999():
    # soma dos dígitos = 36 -> "100100"
    assert solve(9999) == "100100"


# --- Um dígito (1 a 9) ---

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, "1"),
        (2, "10"),
        (3, "11"),
        (4, "100"),
        (5, "101"),
        (6, "110"),
        (7, "111"),
        (8, "1000"),
        (9, "1001"),
    ],
)
def test_r1_um_digito_nao_nulo(n, esperado):
    assert solve(n) == esperado


# --- Dígitos zero intercalados não alteram a soma ---

def test_r1_zeros_internos_nao_alteram_soma():
    # 101 -> soma 2 -> "10"
    assert solve(101) == "10"


def test_r1_potencias_de_dez_resultam_1():
    assert solve(10) == "1"
    assert solve(100) == "1"
    assert solve(1000) == "1"


# --- Soma que produz potências de dois e outros valores binários ---



# --- Formato da saída: string de binário sem prefixo ---

def test_r1_retorno_e_string():
    assert isinstance(solve(147), str)


def test_r1_retorno_nao_contem_prefixo_0b():
    assert not solve(147).startswith("0b")


def test_r1_retorno_contem_apenas_0_e_1():
    resultado = solve(9876)
    assert set(resultado) <= {"0", "1"}


def test_r1_soma_maxima_dentro_do_dominio():
    # 9999 é o maior N com 4 dígitos; soma máxima de 4 dígitos é 36
    assert solve(9999) == bin(36)[2:]
