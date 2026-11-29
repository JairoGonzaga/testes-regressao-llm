"""Testes de regressão para decimal_to_binary.

Fixam o comportamento atual: retorna "db" + binário + "db".
"""
import pytest

from alvo import decimal_to_binary


# R1 — Formato: string com prefixo e sufixo 'db' envolvendo a representação binária


def test_r1_exemplo_15_retorna_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_exemplo_32_retorna_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_retorna_string():
    assert isinstance(decimal_to_binary(5), str)


def test_r1_comeca_com_db():
    assert decimal_to_binary(10).startswith("db")


def test_r1_termina_com_db():
    assert decimal_to_binary(10).endswith("db")


def test_r1_contem_apenas_0_1_entre_prefixo_e_sufixo():
    resultado = decimal_to_binary(202)
    miolo = resultado[2:-2]
    assert miolo
    assert set(miolo) <= {"0", "1"}


def test_r1_comprimento_total_e_tamanho_binario_mais_quatro():
    for n in (1, 2, 7, 8, 255, 1024):
        miolo = bin(n)[2:]
        assert decimal_to_binary(n) == "db" + miolo + "db"
        assert len(decimal_to_binary(n)) == len(miolo) + 4


# R1 — Valores-limite e caminhos da expressão bin(decimal)[2:]


def test_r1_zero_retorna_db0db():
    # bin(0) == '0b0' -> miolo '0'
    assert decimal_to_binary(0) == "db0db"


def test_r1_um_retorna_db1db():
    assert decimal_to_binary(1) == "db1db"


def test_r1_dois_retorna_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_tres_retorna_db11db():
    assert decimal_to_binary(3) == "db11db"


def test_r1_potencia_de_dois_menos_um_todos_uns():
    # 2^k - 1 limite inferior de cada comprimento binário
    assert decimal_to_binary(7) == "db111db"
    assert decimal_to_binary(255) == "db11111111db"


def test_r1_potencia_de_dois_limite_inferior_de_comprimento():
    # 2^k: um '1' seguido de k zeros
    assert decimal_to_binary(8) == "db1000db"
    assert decimal_to_binary(16) == "db10000db"
    assert decimal_to_binary(128) == "db10000000db"


def test_r1_fronteira_entre_comprimentos_binarios():
    # 3 e 4 mudam de quantidade de bits
    assert decimal_to_binary(3) == "db11db"
    assert decimal_to_binary(4) == "db100db"


def test_r1_valor_grande():
    assert decimal_to_binary(1024) == "db10000000000db"
    assert decimal_to_binary(1000) == "db1111101000db"


def test_r1_resultado_e_determinístico():
    assert decimal_to_binary(42) == decimal_to_binary(42)


# R1 — Entradas inválidas / não tratadas pelo código atual

def test_r1_negativo_gera_sinal_no_meio_do_formato():
    # bin(-5) == '-0b101' -> [2:] == 'b101'; comportamento atual fixado
    assert decimal_to_binary(-5) == "dbb101db"


def test_r1_negativo_um_fixa_comportamento_atual():
    assert decimal_to_binary(-1) == "dbb1db"


def test_r1_float_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(3.5)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


def test_r1_bool_true_tratado_como_inteiro():
    # bool é subclasse de int: bin(True) == '0b1'
    assert decimal_to_binary(True) == "db1db"


def test_r1_bool_false_tratado_como_inteiro():
    assert decimal_to_binary(False) == "db0db"
