"""Testes de regressão para flip_case.

Fixam o comportamento atual (correto e em produção) de flip_case.
Qualquer mudança futura que altere esse comportamento deve fazer
algum destes testes falhar.
"""

import pytest

from alvo import flip_case


# ---------------------------------------------------------------------------
# R1 — Inverte maiúsculas e minúsculas (regra da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: 'Hello' -> 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_somente_maiusculas_viram_minusculas():
    assert flip_case('ABC') == 'abc'


def test_r1_misto_alternado():
    assert flip_case('aBcD') == 'AbCd'


def test_r1_inverte_duas_vezes_retorna_original():
    # Fixa a propriedade de involução do swapcase
    assert flip_case(flip_case('Hello World')) == 'Hello World'


# ---------------------------------------------------------------------------
# R1 — Caracteres que não são letras permanecem inalterados
# ---------------------------------------------------------------------------

def test_r1_digitos_permanecem_iguais():
    assert flip_case('123') == '123'


def test_r1_digitos_com_letras():
    assert flip_case('a1B2c3') == 'A1b2C3'


def test_r1_espacos_e_pontuacao_permanecem():
    assert flip_case('Oi, Mundo!') == 'oI, mUNDO!'


def test_r1_espacos_nas_bordas_permanecem():
    assert flip_case('  aB  ') == '  Ab  '


def test_r1_tab_e_quebra_de_linha_permanecem():
    assert flip_case('a\tB\nc') == 'A\tb\nC'


# ---------------------------------------------------------------------------
# R1 — Valores-limite e casos especiais
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_um_caractere_minusculo():
    assert flip_case('a') == 'A'


def test_r1_um_caractere_maiusculo():
    assert flip_case('Z') == 'z'


def test_r1_um_caractere_nao_letra():
    assert flip_case('!') == '!'


def test_r1_limite_inferior_e_superior_do_alfabeto_ascii():
    # Limites 'a'/'z' e 'A'/'Z' dos dois lados das comparações ASCII
    assert flip_case('az') == 'AZ'
    assert flip_case('AZ') == 'az'


def test_r1_caracteres_adjacentes_aos_limites_ascii_nao_mudam():
    # '@' (0x40) e '[' (0x5B) estão fora de A-Z; '`' (0x60) e '{' (0x7B) fora de a-z
    assert flip_case('@[`{') == '@[`{'


def test_r1_string_somente_nao_letras_nao_muda():
    assert flip_case('12 -_.') == '12 -_.'


def test_r1_string_longa_mista():
    entrada = 'The Quick Brown Fox Jumps Over The Lazy Dog 0123456789'
    esperado = 'tHE qUICK bROWN fOX jUMPS oVER tHE lAZY dOG 0123456789'
    assert flip_case(entrada) == esperado


# ---------------------------------------------------------------------------
# R1 — Caracteres Unicode (comportamento de swapcase)
# ---------------------------------------------------------------------------

def test_r1_acentos_latinos_maiusculos_e_minusculos():
    assert flip_case('áÉçÃ') == 'ÁéÇã'


def test_r1_eszett_expande_para_ss_ao_virar_maiuscula():
    # swapcase de 'ß' produz 'SS' (expansão de comprimento)
    assert flip_case('ß') == 'SS'


def test_r1_tipo_de_retorno_e_str():
    assert isinstance(flip_case('Hello'), str)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: levanta AttributeError)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attributeerror():
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_entrada_inteira_levanta_attributeerror():
    with pytest.raises(AttributeError):
        flip_case(123)


def test_r1_entrada_lista_levanta_attributeerror():
    with pytest.raises(AttributeError):
        flip_case(['a', 'B'])


def test_r1_entrada_bytes_levanta_typeerror_ao_comparar_com_str():
    # bytes.swapcase() existe e retorna bytes; a igualdade com str é falsa
    resultado = flip_case(b'Hello')
    assert resultado == b'hELLO'
    assert resultado != 'hELLO'
