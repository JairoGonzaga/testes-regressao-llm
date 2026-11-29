import pytest
from alvo import parse_nested_parens


# R1 — Para cada grupo de parênteses separado por espaços, retornar a
# profundidade máxima de aninhamento.


def test_r1_exemplo_da_docstring():
    # Exemplo literal da especificação
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_citado_na_regra_dois_niveis():
    # (()()) tem no máximo dois níveis de aninhamento
    assert parse_nested_parens('(()())') == [2]


def test_r1_exemplo_citado_na_regra_tres_niveis():
    # ((())) tem três níveis de aninhamento
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_unico_par_simples():
    # Um único par de parênteses tem profundidade 1
    assert parse_nested_parens('()') == [1]


def test_r1_grupos_sem_aninhamento_profundidade_um():
    # Grupos sem aninhamento devem retornar 1 cada
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_r1_ordem_dos_resultados_preserva_ordem_dos_grupos():
    # A saída segue a ordem em que os grupos aparecem na entrada
    assert parse_nested_parens('((())) ()') == [3, 1]
    assert parse_nested_parens('() ((()))') == [1, 3]


def test_r1_profundidade_aumenta_com_mais_niveis():
    assert parse_nested_parens('(((((())))))') == [6]


def test_r1_aninhamento_assimetrico_usa_o_maximo():
    # Profundidade máxima é a do ponto mais fundo, não a média ou a do primeiro
    assert parse_nested_parens('(()(()))') == [3]


def test_r1_grupo_vazio_entre_espacos_nao_contribui_como_profundidade():
    # Espaços extras são separadores; a string vazia não produz grupo
    # válido de profundidade (comportamento de borda: sem grupos -> lista vazia)
    assert parse_nested_parens('') == []


def test_r1_string_somente_com_espacos_resulta_em_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_separadores_multiplos_entre_grupos():
    # Múltiplos espaços entre grupos não alteram o resultado
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_grupo_com_profundidade_igual_ao_numero_de_aberturas_consecutivas():
    # Cada abertura consecutiva aumenta a profundidade em 1
    assert parse_nested_parens('((((' + '))))') == [4]
