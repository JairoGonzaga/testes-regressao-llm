import pytest
from alvo import circular_shift


# R1 - Rotação circular dos dígitos para a direita por `shift`, retorno em string.

def test_r1_exemplo_docstring_shift_1():
    # Exemplo da docstring: circular_shift(12, 1) -> "21"
    assert circular_shift(12, 1) == "21"


def test_r1_exemplo_docstring_shift_2_igual_ao_tamanho():
    # Exemplo da docstring: shift == len(s) -> rotação completa, mesma string
    assert circular_shift(12, 2) == "12"


def test_r1_shift_zero_mantem_string():
    # shift == 0 -> s[len(s):] + s[:len(s)] == s
    assert circular_shift(12345, 0) == "12345"


def test_r1_shift_1_rotaciona_um_digito():
    assert circular_shift(12345, 1) == "51234"


def test_r1_shift_2_rotaciona_dois_digitos():
    assert circular_shift(12345, 2) == "45123"


def test_r1_shift_menor_que_tamanho_meio_da_string():
    assert circular_shift(12345, 3) == "34512"


def test_r1_shift_igual_ao_tamanho_menos_um():
    # shift == len(s) - 1
    assert circular_shift(12345, 4) == "23451"


# R1 (limite de fronteira) - shift == len(s) entra no ramo else (rotação completa).

def test_r1_limite_shift_igual_ao_numero_de_digitos():
    assert circular_shift(12345, 5) == "12345"


# R1 (limite de fronteira) - shift == len(s) + 1 entra no ramo if (reversão).

def test_r1_limite_shift_um_acima_do_numero_de_digitos_reverte():
    assert circular_shift(12345, 6) == "54321"


def test_r1_shift_muito_maior_que_numero_de_digitos_reverte():
    assert circular_shift(12, 100) == "21"


def test_r1_reversao_com_numero_de_um_digito():
    # len(s) == 1; shift 2 > 1 -> reversão de um dígito é o próprio dígito
    assert circular_shift(7, 2) == "7"


def test_r1_um_digito_shift_zero():
    assert circular_shift(7, 0) == "7"


def test_r1_um_digito_shift_igual_ao_tamanho():
    assert circular_shift(7, 1) == "7"


def test_r1_numero_zero():
    assert circular_shift(0, 0) == "0"
    assert circular_shift(0, 1) == "0"


def test_r1_numero_negativo_inclui_sinal_na_string():
    # str(-12) == "-12" (len 3): o sinal participa da rotação
    assert circular_shift(-12, 1) == "2-1"


def test_r1_numero_negativo_reversao():
    # shift > len("-12") == 3 -> reversão da string incluindo o sinal
    assert circular_shift(-12, 4) == "21-"


def test_r1_numero_grande():
    assert circular_shift(1234567890, 3) == "7891234560"


def test_r1_shift_negativo_entra_no_ramo_else_com_slice_inesperado():
    # shift < 0 não é tratado pela regra; comportamento atual:
    # shift = -1, len = 3 -> s[4:] + s[:4] = "" + "123" = "123"
    assert circular_shift(123, -1) == "123"


def test_r1_shift_negativo_maior_em_modulo_que_tamanho():
    # shift = -5, len = 3 -> s[8:] + s[:8] = "" + "123" = "123"
    assert circular_shift(123, -5) == "123"


def test_r1_retorno_e_sempre_string():
    assert isinstance(circular_shift(12, 1), str)
    assert isinstance(circular_shift(12, 5), str)


def test_r1_x_como_string_numerica_tambem_funciona():
    # str("12") == "12"; comportamento atual aceita a entrada via str()
    assert circular_shift("12", 1) == "21"


def test_r1_x_float_usa_representacao_str():
    # str(1.5) == "1.5" (len 3); shift 1 -> "5" + "1." = "51."
    assert circular_shift(1.5, 1) == "51."


def test_r1_x_none_levanta_erro_de_tipo_em_shift_comparado():
    # str(None) == "None" (len 4); shift None levanta TypeError na comparação
    with pytest.raises(TypeError):
        circular_shift(12, None)


def test_r1_shift_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, "1")
