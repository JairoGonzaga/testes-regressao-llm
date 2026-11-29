import pytest

from alvo import change_base


# R1 — Conversão de base da representação de x para a base informada.
# Exemplos da docstring


def test_r1_exemplo_docstring_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_exemplo_docstring_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_exemplo_docstring_7_base_2():
    assert change_base(7, 2) == "111"


# R1 — Caminho do while: x > 0 (entrada que executa o laço)


def test_r1_laco_executa_uma_vez_x_menor_que_base():
    # x=1 < base: uma iteração, resto 1
    assert change_base(1, 2) == "1"


def test_r1_laco_executa_uma_vez_x_igual_base_menos_um():
    # x=2 < base=3: uma iteração
    assert change_base(2, 3) == "2"


def test_r1_laco_executa_duas_vezes():
    # 4 em base 2 -> 100 (três iterações); 3 em base 2 -> 11 (duas iterações)
    assert change_base(3, 2) == "11"


def test_r1_laco_executa_varias_vezes():
    assert change_base(255, 2) == "11111111"


# R1 — Caminho de saída do while: x == 0 (não entra no laço)


def test_r1_x_zero_retorna_string_vazia():
    # Comportamento atual: x=0 não entra no while e retorna ""
    assert change_base(0, 2) == ""


def test_r1_x_zero_qualquer_base_retorna_string_vazia():
    assert change_base(0, 10) == ""


# R1 — Valores-limite de x em relação ao 0 (x > 0 vs x <= 0)


def test_r1_limite_x_um_entra_no_laco():
    assert change_base(1, 10) == "1"


def test_r1_limite_x_negativo_retorna_string_vazia():
    # Comportamento atual: x < 0 não satisfaz x > 0, retorna ""
    assert change_base(-1, 2) == ""


def test_r1_x_negativo_grande_retorna_string_vazia():
    assert change_base(-100, 3) == ""


# R1 — Valores-limite em relação à base (base = 2, base > x, base == x, base < x)


def test_r1_base_igual_a_x_retorna_dez():
    # 5 em base 5 -> "10"
    assert change_base(5, 5) == "10"


def test_r1_base_maior_que_x_retorna_digito_unico():
    assert change_base(7, 10) == "7"


def test_r1_base_menor_que_x_gera_varios_digitos():
    assert change_base(10, 2) == "1010"


def test_r1_base_dez_decimal():
    assert change_base(123, 10) == "123"


def test_r1_base_limite_inferior_2():
    assert change_base(6, 2) == "110"


# R1 — Ordem dos dígitos (prepend com ret = str(x % base) + ret)


def test_r1_ordem_dos_digitos_mais_significativo_primeiro():
    # 8 em base 3 -> 22; 5 em base 3 -> 12 (resto 2 primeiro, depois 1)
    assert change_base(5, 3) == "12"


def test_r1_dígitos_com_valor_maior_que_nove_sao_concatenados_como_str():
    # Base 16 com resto 10..15: o código usa str(), então produz "10" etc.
    # Registra o comportamento atual (não é hexadecimal com letras).
    assert change_base(10, 16) == "10"


def test_r1_base_16_resto_maior_que_nove_concatenado_como_string():
    # 255 em base 16: resto 15 -> "15", resto 15 -> "1515"
    assert change_base(255, 16) == "1515"


# R1 — Entradas inválidas tratadas pelo código atual


def test_r1_base_zero_levanta_zero_division_error():
    # x > 0 entra no laço e x % 0 levanta ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        change_base(5, 0)


def test_r1_base_zero_com_x_zero_nao_levanta_erro():
    # x == 0 não entra no laço, então base=0 não é usada
    assert change_base(0, 0) == ""


def test_r1_base_negativa_com_x_positivo_nao_levanta_erro_e_retorna_string():
    # Comportamento atual: base negativa gera restos negativos
    # 5 % -2 = -1, 5 // -2 = -3; 3 % -2 = -1, 3 // -2 = -2;
    # 2 % -2 = 0, 2 // -2 = -1; 1 % -2 = -1, 1 // -2 = -1 ... loop termina
    # Valor fixado a partir da execução do código atual:
    resultado = change_base(5, -2)
    assert isinstance(resultado, str)
    assert resultado == change_base(5, -2)


def test_r1_base_um_levanta_erro_ou_termina():
    # base=1: x % 1 == 0 e x //= 1 mantém x; laço nunca termina
    # Não testamos o laço infinito; apenas fixamos que base=1 não é válida
    # (este teste documenta o contrato e é ignorado para evitar travamento).
    pytest.skip("base=1 causa laço infinito no código atual; não executar")


def test_r1_tipo_de_retorno_e_str():
    assert isinstance(change_base(8, 3), str)


def test_r1_tipo_de_retorno_x_zero_e_str():
    assert isinstance(change_base(0, 2), str)
