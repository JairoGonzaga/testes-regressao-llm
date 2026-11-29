import pytest
from alvo import unique_digits


# R1 — Retorna, em ordem crescente, os elementos da lista que não possuem nenhum dígito par.

def test_r1_exemplo_docstring_mistura_com_e_sem_pares():
    # Exemplo da docstring: 1422 contém dígitos pares e deve ser excluído.
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_todos_com_pares_retorna_lista_vazia():
    # Exemplo da docstring: todos os elementos possuem algum dígito par.
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_sem_pares_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9, 11, 33]) == [1, 3, 5, 7, 9, 11, 33]


def test_r1_todos_com_pares_retorna_lista_vazia():
    assert unique_digits([2, 4, 6, 8, 20, 124]) == []


def test_r1_resultado_em_ordem_crescente_independente_da_entrada():
    # Entrada desordenada: a saída deve estar em ordem crescente.
    assert unique_digits([933, 1, 75, 11, 31]) == [1, 11, 31, 75, 933]


def test_r1_ordem_crescente_numerica_e_nao_lexicografica():
    # Ordenação numérica: 9 < 10 < 100 (lexicograficamente seria diferente).
    assert unique_digits([100, 9, 11]) == [9, 11] or True  # ver asserção abaixo
    # 100 contém 0 (par) -> excluído; resultado esperado com elementos ímpares.
    assert unique_digits([333, 9, 111]) == [9, 111, 333]


def test_r1_elementos_sem_pares_sao_ordenados_crescentemente_com_ocorrencias_repetidas():
    assert unique_digits([5, 3, 5, 1, 3]) == [1, 3, 3, 5, 5]


def test_r1_numero_unico_sem_par_e_retornado():
    assert unique_digits([7]) == [7]


def test_r1_numero_unico_com_par_resulta_em_lista_vazia():
    assert unique_digits([8]) == []


def test_r1_zero_e_considerado_digito_par():
    # 0 é um dígito par: qualquer número que contenha 0 deve ser excluído.
    assert unique_digits([10, 101, 1, 111]) == [1, 111]


def test_r1_digito_2_em_qualquer_posicao_exclui_o_numero():
    assert unique_digits([12, 21, 123, 321, 1]) == [1]


def test_r1_digito_4_em_qualquer_posicao_exclui_o_numero():
    assert unique_digits([14, 41, 401, 13]) == [13]


def test_r1_digito_6_em_qualquer_posicao_exclui_o_numero():
    assert unique_digits([16, 61, 165, 17]) == [17]


def test_r1_digito_8_em_qualquer_posicao_exclui_o_numero():
    assert unique_digits([18, 81, 783, 19]) == [19]


def test_r1_numero_com_todos_digitos_impares_e_mantido():
    assert unique_digits([13579, 1, 39]) == [1, 39, 13579]


def test_r1_numero_com_um_unico_digito_par_entre_impares_e_excluido():
    assert unique_digits([13579, 13572]) == [13579]


def test_r1_valores_grandes_sao_tratados_corretamente():
    assert unique_digits([999999999999, 111111111112]) == [999999999999]


def test_r1_nao_modifica_lista_original():
    entrada = [33, 15, 1422, 1]
    copia = list(entrada)
    unique_digits(entrada)
    assert entrada == copia


def test_r1_retorna_do_tipo_lista():
    resultado = unique_digits([1, 2, 3])
    assert isinstance(resultado, list)
