import pytest
from alvo import rolling_max


# R1 — Para cada posição, o resultado é o máximo de todos os elementos
# da sequência até aquele momento (inclusive).

def test_r1_exemplo_da_docstring():
    # Caso exato apresentado na especificação.
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_sequencia_crescente_retorna_os_proprios_valores():
    # Em sequência estritamente crescente, o máximo acumulado é o próprio elemento.
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_o_primeiro_maximo():
    # Em sequência decrescente, o máximo acumulado é sempre o primeiro elemento.
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_valores_iguais_mantem_o_mesmo_maximo():
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_r1_maximo_no_meio_propaga_para_frente():
    # O maior valor aparece no meio e deve persistir até o fim.
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_r1_numeros_negativos():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_zero_e_negativos_misturados():
    assert rolling_max([-1, 0, -2, 0, -3]) == [-1, 0, 0, 0, 0]


def test_r1_elemento_unico_limite_inferior():
    # Fronteira: lista com um único elemento retorna lista com esse mesmo elemento.
    assert rolling_max([42]) == [42]


def test_r1_comprimento_do_resultado_igual_ao_da_entrada():
    # Cada posição da entrada gera exatamente uma posição na saída.
    entrada = [3, 1, 4, 1, 5, 9, 2, 6]
    resultado = rolling_max(entrada)
    assert len(resultado) == len(entrada)


def test_r1_lista_vazia_limite():
    # Fronteira: lista vazia não possui momentos na sequência, logo o resultado é vazio.
    assert rolling_max([]) == []


def test_r1_valores_grandes():
    assert rolling_max([10**9, 10**6, 10**12, 5]) == [10**9, 10**9, 10**12, 10**12]
