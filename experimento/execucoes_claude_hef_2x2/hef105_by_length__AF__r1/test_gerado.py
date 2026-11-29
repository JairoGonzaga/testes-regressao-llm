import pytest
from alvo import by_length


# R1 — Ordena os inteiros entre 1 e 9 (inclusive), inverte o resultado e
# substitui cada dígito pelo nome correspondente.

def test_r1_exemplo_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_array_vazio_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_numeros_estranhos_sao_ignorados():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_todos_os_digitos_de_um_a_nove_mapeados():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One"
    ]


def test_r1_ordenacao_antes_da_inversao():
    # Ordena crescente, depois inverte: resultado deve ser decrescente pelos nomes
    arr = [3, 1, 2]
    assert by_length(arr) == ["Three", "Two", "One"]


def test_r1_repeticoes_sao_preservadas():
    arr = [5, 5, 5]
    assert by_length(arr) == ["Five", "Five", "Five"]


# R1 — Valores-limite da faixa 1..9

def test_r1_limite_inferior_um_e_mapeado():
    assert by_length([1]) == ["One"]


def test_r1_limite_superior_nove_e_mapeado():
    assert by_length([9]) == ["Nine"]


def test_r1_zero_e_ignorado():
    # 0 está fora da faixa 1..9
    assert by_length([0]) == []


def test_r1_dez_e_ignorado():
    # 10 está fora da faixa 1..9
    assert by_length([10]) == []


def test_r1_valores_logo_fora_da_faixa_sao_ignorados():
    arr = [0, 10, -1]
    assert by_length(arr) == []


def test_r1_limites_misturados_com_valores_invalidos():
    arr = [0, 1, 9, 10]
    assert by_length(arr) == ["Nine", "One"]


# R1 — Entradas fora da faixa são ignoradas (negativos, grandes valores)

def test_r1_negativos_sao_ignorados():
    assert by_length([-1, -5, -9]) == []


def test_r1_valores_grandes_sao_ignorados():
    assert by_length([55, 100, 1000]) == []


def test_r1_mistura_validos_e_invalidos_mantem_apenas_validos():
    arr = [2, 1, 1, 4, 5, 8, 2, 3, 0, 11, -3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_apenas_invalidos_resulta_em_lista_vazia():
    assert by_length([0, -2, 10, 42]) == []
