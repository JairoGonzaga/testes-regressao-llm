import pytest

from alvo import count_up_to


# R1 — Retorna a lista dos primeiros primos estritamente menores que n.

@pytest.mark.parametrize(
    "n, esperado",
    [
        (5, [2, 3]),
        (11, [2, 3, 5, 7]),
        (20, [2, 3, 5, 7, 11, 13, 17, 19]),
        (18, [2, 3, 5, 7, 11, 13, 17]),
    ],
)
def test_r1_exemplos_da_docstring(n, esperado):
    assert count_up_to(n) == esperado


def test_r1_zero_retorna_lista_vazia():
    assert count_up_to(0) == []


def test_r1_um_retorna_lista_vazia():
    assert count_up_to(1) == []


def test_r1_dois_retorna_lista_vazia_pois_primo_deve_ser_menor_que_n():
    # 2 não é menor que 2, logo não entra no resultado.
    assert count_up_to(2) == []


def test_r1_tres_retorna_apenas_dois():
    # 3 não é menor que 3; apenas 2 satisfaz a regra.
    assert count_up_to(3) == [2]


def test_r1_quatro_inclui_primo_imediatamente_abaixo_do_limite():
    assert count_up_to(4) == [2, 3]


def test_r1_limite_em_primo_exclui_o_proprio_primo():
    # Fronteira: n é primo (7), e 7 não deve aparecer no resultado.
    assert count_up_to(7) == [2, 3, 5]


def test_r1_limite_logo_apos_primo_inclui_o_primo():
    # Fronteira: n = primo + 1 (8), e 7 deve aparecer no resultado.
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_resultado_contem_apenas_primos_e_todos_menores_que_n():
    resultado = count_up_to(50)
    assert all(x < 50 for x in resultado)
    assert resultado == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def test_r1_resultado_e_lista_ordenada_crescente():
    resultado = count_up_to(30)
    assert resultado == sorted(resultado)
    assert len(set(resultado)) == len(resultado)


def test_r1_retorna_lista():
    assert isinstance(count_up_to(10), list)
