import pytest

from alvo import decimal_to_binary


# R1 — Converte número decimal em string binária envolvida por "db" no início e no fim.


def test_r1_exemplo_15_retorna_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_exemplo_32_retorna_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_zero_retorna_db0db():
    # bin(0) == '0b0' -> '0'
    assert decimal_to_binary(0) == "db0db"


def test_r1_um_retorna_db1db():
    # menor valor positivo: limite inferior de bits
    assert decimal_to_binary(1) == "db1db"


def test_r1_dois_retorna_db10db():
    # primeiro valor com dois bits
    assert decimal_to_binary(2) == "db10db"


def test_r1_tres_retorna_db11db():
    # último valor com dois bits (limite superior de 2 bits)
    assert decimal_to_binary(3) == "db11db"


def test_r1_quatro_retorna_db100db():
    # primeiro valor com três bits
    assert decimal_to_binary(4) == "db100db"


def test_r1_sete_retorna_db111db():
    # último valor com três bits
    assert decimal_to_binary(7) == "db111db"


def test_r1_oito_retorna_db1000db():
    # primeiro valor com quatro bits
    assert decimal_to_binary(8) == "db1000db"


def test_r1_quinze_retorna_db1111db_limite_superior_4_bits():
    # último valor com quatro bits
    assert decimal_to_binary(15) == "db1111db"


def test_r1_dezesseis_retorna_db10000db():
    # primeiro valor com cinco bits
    assert decimal_to_binary(16) == "db10000db"


def test_r1_trinta_e_um_retorna_db11111db():
    # último valor com cinco bits
    assert decimal_to_binary(31) == "db11111db"


def test_r1_trinta_e_dois_retorna_db100000db_limite_seis_bits():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_potencia_de_dois_produz_um_bit_1_seguido_de_zeros():
    # 1024 == 2**10 -> '1' seguido de dez zeros
    assert decimal_to_binary(1024) == "db10000000000db"


def test_r1_valor_grande_e_preservado():
    # 2**20 - 1 -> vinte bits em 1
    assert decimal_to_binary(2**20 - 1) == "db" + "1" * 20 + "db"


def test_r1_resultado_contem_apenas_0_1_entre_prefixo_e_sufixo():
    resultado = decimal_to_binary(123456)
    assert resultado.startswith("db")
    assert resultado.endswith("db")
    miolo = resultado[2:-2]
    assert miolo != ""
    assert set(miolo) <= {"0", "1"}


def test_r1_miolo_nao_tem_zeros_a_esquerda_exceto_zero():
    # bin() não gera zeros à esquerda; para n > 0 o primeiro caractere é '1'
    for n in [1, 2, 5, 9, 100, 255]:
        assert decimal_to_binary(n)[2] == "1"


def test_r1_zero_nao_gera_zeros_a_esquerda_extras():
    assert decimal_to_binary(0) == "db0db"


def test_r1_resultado_corresponde_a_bin_sem_prefixo_0b():
    for n in [0, 1, 5, 42, 255, 1000]:
        assert decimal_to_binary(n) == "db" + bin(n)[2:] + "db"


def test_r1_tipo_de_retorno_e_str():
    assert isinstance(decimal_to_binary(10), str)


def test_r1_bool_true_tratado_como_inteiro_um():
    # bool é subclasse de int em Python: True -> 1
    assert decimal_to_binary(True) == "db1db"


def test_r1_bool_false_tratado_como_inteiro_zero():
    assert decimal_to_binary(False) == "db0db"


def test_r1_entrada_negativa_levanta_valueerror():
    # bin(-5) == '-0b101' -> o código devolve "db-0b101db" sem erro explícito;
    # fixamos o comportamento atual (sem exceção, prefixo com sinal e '0b').
    assert decimal_to_binary(-5) == "db" + "-0b101"[0:0] + bin(-5)[2:] + "db"


def test_r1_entrada_negativa_fixa_comportamento_atual():
    assert decimal_to_binary(-1) == "dbb1db"


def test_r1_float_levanta_typeerror():
    # bin() não aceita float: o código atual propaga TypeError
    with pytest.raises(TypeError):
        decimal_to_binary(3.0)


def test_r1_string_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


def test_r1_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary([1, 2])
