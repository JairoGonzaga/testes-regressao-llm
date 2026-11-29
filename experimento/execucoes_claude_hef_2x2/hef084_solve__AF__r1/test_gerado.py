import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, retornada como string binária

def test_r1_exemplo_1000_retorna_1():
    # Soma dos dígitos de 1000 é 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_150_retorna_110():
    # Soma dos dígitos de 150 é 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_147_retorna_1100():
    # Soma dos dígitos de 147 é 12 -> "1100"
    assert solve(147) == "1100"


def test_r1_limite_inferior_zero_retorna_0():
    # 0 ≤ N: o limite inferior é válido; soma dos dígitos de 0 é 0 -> "0"
    assert solve(0) == "0"


def test_r1_limite_inferior_um_digito_retorna_representacao_binaria():
    # N de um dígito: soma é o próprio dígito; 5 -> "101"
    assert solve(5) == "101"


def test_r1_limite_superior_10000_retorna_1():
    # N = 10000 é o limite superior válido; soma dos dígitos é 1 -> "1"
    assert solve(10000) == "1"


def test_r1_limite_superior_9999_retorna_36_em_binario():
    # Soma dos dígitos de 9999 é 36 -> "100100"
    assert solve(9999) == "100100"


def test_r1_resultado_e_string():
    # Output: a string of binary number
    assert isinstance(solve(147), str)


def test_r1_resultado_contem_apenas_digitos_binarios():
    # Output: a string of binary number
    resultado = solve(9999)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


def test_r1_soma_um_digito_nove_retorna_1001():
    # Soma dos dígitos de 9 é 9 -> "1001"
    assert solve(9) == "1001"


def test_r1_soma_que_e_potencia_de_dois_retorna_forma_binaria_correta():
    # Soma dos dígitos de 8 é 8 -> "1000"
    assert solve(8) == "1000"
