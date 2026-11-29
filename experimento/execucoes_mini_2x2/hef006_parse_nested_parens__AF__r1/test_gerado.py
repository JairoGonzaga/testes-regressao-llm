import pytest
from alvo import parse_nested_parens


# R1 — Exemplo da docstring: cada grupo separado por espaços gera a profundidade máxima de aninhamento.
def test_r1_exemplo_da_docstring():
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


# R1 — Exemplos citados na descrição: (()()) tem nível 2 e ((())) tem nível 3.
def test_r1_exemplo_nivel_dois():
    assert parse_nested_parens('(()())') == [2]


def test_r1_exemplo_nivel_tres():
    assert parse_nested_parens('((()))') == [3]


# R1 — Um único par de parênteses vazio tem profundidade 1.
def test_r1_par_unico_vazio_profundidade_um():
    assert parse_nested_parens('()') == [1]


# R1 — Grupo com parênteses sem aninhamento (lado a lado) tem profundidade 1.
def test_r1_parenteses_lado_a_lado_profundidade_um():
    assert parse_nested_parens('()()()') == [1]


# R1 — Cada grupo é avaliado independentemente; a ordem de saída segue a ordem de entrada.
def test_r1_resultados_na_mesma_ordem_dos_grupos():
    assert parse_nested_parens('((())) () (())') == [3, 1, 2]


# R1 — Grupos de profundidades diferentes são todos reportados individualmente.
def test_r1_profundidades_variadas():
    assert parse_nested_parens('((((())))) ()') == [5, 1]


# R1 — Espaços separam os grupos; um único grupo sem espaços gera uma lista de um elemento.
def test_r1_um_grupo_gera_lista_de_um_elemento():
    result = parse_nested_parens('(()())')
    assert isinstance(result, list)
    assert len(result) == 1


# R1 — Grupos com nível de aninhamento igual a 0 não se aplicam; a profundidade máxima de um grupo com
# muitas aberturas antes de fechar é o pico de aninhamento, não o número total de parênteses.
def test_r1_profundidade_e_pico_nao_total_de_parenteses():
    assert parse_nested_parens('(()(()))') == [3]


# R1 — Entrada vazia: nenhum grupo presente, resultado vazio.
def test_r1_entrada_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []
