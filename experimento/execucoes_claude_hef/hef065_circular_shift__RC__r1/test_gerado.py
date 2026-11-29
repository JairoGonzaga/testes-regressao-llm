import pytest
from alvo import circular_shift


# R1 — deslocamento circular dos dígitos para a direita; se shift > número de dígitos,
# retorna os dígitos invertidos.

# --- Exemplos da docstring ---

def test_r1_docstring_exemplo_shift_1():
    assert circular_shift(12, 1) == "21"


def test_r1_docstring_exemplo_shift_2_igual_ao_numero_de_digitos():
    # shift == len(s) -> caminho else, slice vazio + s inteiro
    assert circular_shift(12, 2) == "12"


# --- Caminho if: shift > len(s) -> retorna reversed ---

def test_r1_shift_maior_que_numero_de_digitos_retorna_invertido():
    assert circular_shift(12, 3) == "21"


def test_r1_shift_muito_maior_que_numero_de_digitos_retorna_invertido():
    assert circular_shift(12345, 100) == "54321"


def test_r1_shift_um_acima_do_numero_de_digitos_limite_superior_if():
    # shift == len(s) + 1 -> primeiro valor que entra no ramo if
    assert circular_shift(123, 4) == "321"


# --- Caminho else: shift == len(s) (limite exato, lado do else) ---

def test_r1_shift_igual_ao_numero_de_digitos_nao_inverte():
    assert circular_shift(123, 3) == "123"


def test_r1_shift_igual_ao_numero_de_digitos_numero_de_um_digito():
    assert circular_shift(7, 1) == "7"


# --- Caminho else: 0 < shift < len(s) (deslocamento real) ---

def test_r1_shift_um_em_numero_de_tres_digitos():
    assert circular_shift(123, 1) == "312"


def test_r1_shift_dois_em_numero_de_tres_digitos():
    assert circular_shift(123, 2) == "231"


def test_r1_shift_um_em_numero_de_quatro_digitos():
    assert circular_shift(1234, 1) == "4123"


def test_r1_shift_tres_em_numero_de_quatro_digitos():
    assert circular_shift(1234, 3) == "2341"


# --- Limite inferior: shift == 0 (else, s[len(s):] + s[:len(s)] == s) ---

def test_r1_shift_zero_retorna_numero_original():
    assert circular_shift(123, 0) == "123"


def test_r1_shift_zero_numero_de_um_digito():
    assert circular_shift(5, 0) == "5"


# --- Limite: um dígito ---

def test_r1_numero_de_um_digito_shift_um_iguala_len_retorna_original():
    assert circular_shift(9, 1) == "9"


def test_r1_numero_de_um_digito_shift_dois_excede_len_retorna_invertido():
    # um dígito: reversed == original
    assert circular_shift(9, 2) == "9"


# --- Zeros à esquerda não existem em int, mas zeros internos sim ---

def test_r1_numero_com_zero_interno_shift_um():
    assert circular_shift(102, 1) == "210"


def test_r1_numero_com_zero_interno_shift_maior_que_len_inverte():
    assert circular_shift(102, 5) == "201"


def test_r1_numero_zero_shift_zero():
    assert circular_shift(0, 0) == "0"


def test_r1_numero_zero_shift_um():
    assert circular_shift(0, 1) == "0"


def test_r1_numero_zero_shift_maior_que_len_inverte():
    assert circular_shift(0, 2) == "0"


# --- Números negativos: str(x) inclui o sinal ---

def test_r1_numero_negativo_shift_um_desloca_caractere_do_sinal():
    # s = "-12", len = 3; shift 1 -> "2" + "-1"
    assert circular_shift(-12, 1) == "2-1"


def test_r1_numero_negativo_shift_igual_ao_len_nao_inverte():
    assert circular_shift(-12, 3) == "-12"


def test_r1_numero_negativo_shift_maior_que_len_inverte_com_sinal():
    # s = "-12" invertido -> "21-"
    assert circular_shift(-12, 4) == "21-"


# --- Valores grandes ---



def test_r1_numero_grande_shift_maior_que_len_inverte():
    assert circular_shift(1234567890, 11) == "0987654321"


# --- Entradas inválidas: o código não as trata explicitamente; o comportamento
# atual é lançar exceção ao operar com tipos incompatíveis ---

def test_r1_shift_negativo_produz_deslocamento_pela_semantica_do_slice():
    # shift = -1 -> shift > len(s) é falso -> s[len(s)+1:] + s[:len(s)+1]
    # s[4:] = "" e s[:4] = "123" para s="123"
    assert circular_shift(123, -1) == "123"


def test_r1_shift_negativo_grande_mantem_slices_atuais():
    # s = "123", shift = -5 -> len - shift = 8 -> s[8:] = "" e s[:8] = "123"
    assert circular_shift(123, -5) == "123"




def test_r1_shift_none_lanca_type_error():
    with pytest.raises(TypeError):
        circular_shift(123, None)


def test_r1_shift_string_lanca_type_error():
    with pytest.raises(TypeError):
        circular_shift(123, "1")
