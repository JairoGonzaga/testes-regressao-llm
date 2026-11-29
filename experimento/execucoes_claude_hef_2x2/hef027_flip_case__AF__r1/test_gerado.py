import pytest
from alvo import flip_case


# R1 — Para uma string dada, caracteres minúsculos viram maiúsculos e
# maiúsculos viram minúsculos.

def test_r1_exemplo_da_docstring():
    # Caso exato da docstring: 'Hello' -> 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_somente_maiusculas_viram_minusculas():
    assert flip_case('XYZ') == 'xyz'


def test_r1_mistura_alternada():
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_r1_string_vazia():
    # Fronteira: sem caracteres, nada a inverter.
    assert flip_case('') == ''


def test_r1_sem_letras_permanece_igual():
    # Caracteres que não são letras não têm caixa a alternar.
    assert flip_case('123 !?') == '123 !?'


def test_r1_letras_e_nao_letras_misturados():
    assert flip_case('a1B2-c3') == 'A1b2-C3'


def test_r1_inverter_duas_vezes_restaura_original():
    # Propriedade: aplicar a inversão duas vezes devolve a string original.
    original = 'Hello World 123'
    assert flip_case(flip_case(original)) == original


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('a', 'A'),
        ('A', 'a'),
        ('Z', 'z'),
        ('z', 'Z'),
    ],
)
def test_r1_caractere_unico_fronteira(entrada, esperado):
    # Fronteira: string de um único caractere, em ambos os sentidos.
    assert flip_case(entrada) == esperado
