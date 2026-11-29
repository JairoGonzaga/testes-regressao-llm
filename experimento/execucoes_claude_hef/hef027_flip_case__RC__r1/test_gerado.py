"""Testes de regressão para flip_case.

Fixam o comportamento atual (em produção) de flip_case: inverte maiúsculas e
minúsculas de cada caractere da string. Qualquer mudança futura que altere
esse comportamento deve fazer algum teste falhar.
"""

import pytest

from alvo import flip_case


# ---------------------------------------------------------------------------
# R1 — Inverter maiúsculas e minúsculas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: 'Hello' -> 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_somente_maiusculas_viram_minusculas():
    assert flip_case('XYZ') == 'xyz'


def test_r1_mistura_maiusculas_e_minusculas():
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_r1_inicio_maiusculo_resto_minusculo():
    assert flip_case('Python') == 'pYTHON'


def test_r1_inicio_minusculo_resto_maiusculo():
    assert flip_case('pYTHON') == 'Python'


def test_r1_flip_duas_vezes_restaura_original():
    original = 'Hello World 123'
    assert flip_case(flip_case(original)) == original


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite de caracteres
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_caractere_unico_minusculo():
    assert flip_case('a') == 'A'


def test_r1_caractere_unico_maiusculo():
    assert flip_case('Z') == 'z'


def test_r1_limites_alfabeto_minusculo():
    # Primeira e última letras minúsculas ASCII
    assert flip_case('az') == 'AZ'


def test_r1_limites_alfabeto_maiusculo():
    # Primeira e última letras maiúsculas ASCII
    assert flip_case('AZ') == 'az'


def test_r1_fronteira_antes_de_a_e_depois_de_z():
    # Caracteres vizinhos às faixas de letras ASCII não são alterados
    # exceto os que são letras; '@' (antes de 'A') e '[' (depois de 'Z')
    # permanecem iguais.
    assert flip_case('@[') == '@['


def test_r1_fronteira_antes_de_a_minusculo_e_depois_de_z_minusculo():
    # '`' (antes de 'a') e '{' (depois de 'z') permanecem iguais.
    assert flip_case('`{') == '`{'


def test_r1_digitos_nao_sao_alterados():
    assert flip_case('0123456789') == '0123456789'


def test_r1_digitos_limite_zero_e_nove_preservados_com_letras():
    assert flip_case('0a9') == '0A9'


def test_r1_espacos_e_tabs_preservados():
    assert flip_case(' a\tb ') == ' A\tB '


def test_r1_quebras_de_linha_preservadas():
    assert flip_case('aB\ncD\r\nEf') == 'Ab\nCd\r\neF'


def test_r1_pontuacao_preservada():
    assert flip_case('Oi, Mundo! (teste) #1.') == 'oI, mUNDO! (TESTE) #1.'


def test_r1_simbolos_nao_alterados():
    assert flip_case('!@#$%^&*()_+-=[]{};:\'",.<>/?\\|') == '!@#$%^&*()_+-=[]{};:\'",.<>/?\\|'


# ---------------------------------------------------------------------------
# R1 — Caracteres Unicode (comportamento de str.swapcase)
# ---------------------------------------------------------------------------

def test_r1_letras_acentuadas_maiusculas_e_minusculas():
    assert flip_case('Ação') == 'aÇÃO'


def test_r1_letras_acentuadas_minusculas_viram_maiusculas():
    assert flip_case('éàü') == 'ÉÀÜ'


def test_r1_letra_grega_sigma_minuscula():
    # swapcase de 'σ' (minúscula) -> 'Σ' (maiúscula)
    assert flip_case('σ') == 'Σ'


def test_r1_letra_grega_sigma_maiuscula():
    assert flip_case('Σ') == 'σ'


def test_r1_alfabeto_cirilico():
    assert flip_case('Привет') == 'пРИВЕТ'




def test_r1_caractere_sem_caixa_cjk_preservado():
    assert flip_case('你好') == '你好'


def test_r1_emoji_preservado():
    assert flip_case('ab😀CD') == 'AB😀cd'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (o código não as trata explicitamente)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_attribute_error():
    # None não possui .swapcase(); o código propaga AttributeError
    with pytest.raises(AttributeError):
        flip_case(None)


@pytest.mark.parametrize('entrada', [123, 4.5, ['a', 'B'], ('a',), {'a': 1}, b'ab'])
def test_r1_tipos_nao_str_levantam_attribute_error(entrada):
    # Tipos sem o método swapcase() (bytes inclusive, pois swapcase
    # de bytes existe mas a entrada não é str; ver observação abaixo)
    if isinstance(entrada, bytes):
        # bytes possui swapcase(), retornando bytes; o código o aceita
        assert flip_case(entrada) == b'AB'
    else:
        with pytest.raises(AttributeError):
            flip_case(entrada)
