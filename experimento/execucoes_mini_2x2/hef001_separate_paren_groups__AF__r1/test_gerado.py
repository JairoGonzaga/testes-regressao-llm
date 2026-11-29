import pytest
from alvo import separate_paren_groups


# R1 — Separar grupos balanceados e não aninhados entre si, ignorando espaços.

def test_r1_exemplo_da_docstring():
    # Caso do exemplo oficial da especificação.
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_grupo_unico_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_com_aninhamento():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_grupos_sem_espacos_entre_eles():
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r1_grupos_com_espacos_entre_eles():
    assert separate_paren_groups('() (())') == ['()', '(())']


def test_r1_ignora_espacos_dentro_dos_grupos():
    # Espaços internos a um grupo devem ser removidos do resultado.
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_ignora_espacos_no_inicio_e_fim():
    assert separate_paren_groups('   ()   (())   ') == ['()', '(())']


def test_r1_ignora_multiplos_espacos_consecutivos():
    assert separate_paren_groups('(    )    (    )') == ['()', '()']


def test_r1_grupos_nao_aninhados_entre_si_sao_separados():
    # Dois grupos de primeiro nível adjacentes não devem ser unidos.
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupo_profundamente_aninhado_permanece_inteiro():
    # Um grupo com vários níveis de aninhamento é um único elemento.
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_mistura_de_grupos_simples_e_aninhados():
    assert separate_paren_groups('(()()) ((())) () ((())()())') == [
        '(()())',
        '((()))',
        '()',
        '((())()())',
    ]


# Valores-limite

def test_r1_entrada_vazia_retorna_lista_vazia():
    # Sem grupos, o resultado esperado é lista vazia.
    assert separate_paren_groups('') == []


def test_r1_entrada_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_grupo_minimo_de_um_par():
    assert separate_paren_groups('()') == ['()']


def test_r1_muitos_grupos_pequenos_consecutivos():
    assert separate_paren_groups('() () () ()') == ['()', '()', '()', '()']


def test_r1_grupo_com_aninhamento_maximo_em_profundidade():
    deep = '(' * 10 + ')' * 10
    assert separate_paren_groups(deep) == [deep]


# Ordem de saída

def test_r1_preserva_ordem_dos_grupos_na_entrada():
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']
