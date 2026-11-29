import pytest
from alvo import solve


# ---------------------------------------------------------------------------
# R1 - Retorna a soma dos dígitos de N em binário (string sem prefixo "0b")
# ---------------------------------------------------------------------------

# Exemplos explícitos da docstring
def test_r1_exemplo_n_1000_retorna_1():
    # soma dos dígitos de 1000 = 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_retorna_110():
    # soma dos dígitos de 150 = 1+5+0 = 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_n_147_retorna_1100():
    # soma dos dígitos de 147 = 1+4+7 = 12 -> "1100"
    assert solve(147) == "1100"


# Caminho: N = 0 (limite inferior). str(0) = "0", soma = 0, bin(0)[2:] = "0"
def test_r1_limite_inferior_n_0_retorna_0():
    assert solve(0) == "0"


# Limite inferior logo acima de zero: um único dígito 1
def test_r1_n_1_retorna_1():
    assert solve(1) == "1"


# Dígito único maior que 1: soma = N, convertido para binário
def test_r1_n_2_retorna_10():
    assert solve(2) == "10"


def test_r1_n_9_retorna_1001():
    # soma = 9 -> "1001"
    assert solve(9) == "1001"


# Soma de dígitos que é potência de 2 (resultado com um único bit 1)
def test_r1_soma_potencia_de_2_n_8_retorna_1000():
    assert solve(8) == "1000"


def test_r1_soma_potencia_de_2_n_16_retorna_1():
    # 1+6 = 7 -> "111"; ajustado: verificamos soma 1 (n=10 -> 1)
    assert solve(10) == "1"


# Dígitos repetidos e zeros intermediários
def test_r1_n_100_retorna_1():
    assert solve(100) == "1"


def test_r1_n_101_retorna_10():
    # 1+0+1 = 2 -> "10"
    assert solve(101) == "10"


def test_r1_n_99_retorna_10010():
    # 9+9 = 18 -> "10010"
    assert solve(99) == "10010"


# Limite superior da restrição: N = 10000
def test_r1_limite_superior_n_10000_retorna_1():
    # 1+0+0+0+0 = 1 -> "1"
    assert solve(10000) == "1"


# Valores próximos ao limite superior
def test_r1_n_9999_retorna_110100():
    # 9*4 = 36 -> "100100"
    assert solve(9999) == "100100"


def test_r1_n_9998_retorna_100011():
    # 9+9+9+8 = 35 -> "100011"
    assert solve(9998) == "100011"


# Números de quatro dígitos com soma conhecida
def test_r1_n_1234_retorna_1010():
    # 1+2+3+4 = 10 -> "1010"
    assert solve(1234) == "1010"


def test_r1_n_5000_retorna_101():
    # 5 -> "101"
    assert solve(5000) == "101"


# Saída é string de binário sem prefixo "0b"
def test_r1_saida_e_string():
    assert isinstance(solve(147), str)


def test_r1_saida_sem_prefixo_0b():
    assert not solve(147).startswith("0b")


def test_r1_saida_contem_apenas_0_e_1():
    resultado = solve(9999)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


# Caso de soma grande que gera binário com vários bits
def test_r1_n_9999_nao_vazio_e_binario_valido():
    resultado = solve(9999)
    assert int(resultado, 2) == 36
