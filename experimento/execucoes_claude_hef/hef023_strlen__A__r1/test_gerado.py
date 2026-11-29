import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida.

def test_r1_string_vazia_retorna_zero():
    # Exemplo da docstring: strlen('') == 0
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    # Exemplo da docstring: strlen('abc') == 3
    assert strlen('abc') == 3


def test_r1_string_de_um_caractere_retorna_um():
    # Valor-limite: menor comprimento não vazio
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    # Espaços são caracteres e devem ser contados
    assert strlen('   ') == 3
    assert strlen('a b c') == 5


def test_r1_string_com_caracteres_nao_ascii_conta_caracteres():
    # Cada caractere (não o número de bytes) conta como uma unidade
    assert strlen('ção') == 3
    assert strlen('é') == 1


def test_r1_string_longa_retorna_comprimento_correto():
    texto = 'x' * 1000
    assert strlen(texto) == 1000


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', 0),
        ('a', 1),
        ('ab', 2),
        ('abc', 3),
        ('hello world', 11),
    ],
)
def test_r1_parametrizado_comprimentos(entrada, esperado):
    assert strlen(entrada) == esperado
