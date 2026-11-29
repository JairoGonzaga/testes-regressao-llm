import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados e não aninhados entre si, ignorando espaços.

def test_r1_exemplo_da_docstring():
    # Verifica o exemplo canônico da especificação.
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_grupo_unico_simples():
    # Um único grupo balanceado deve ser retornado como lista com um elemento.
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_com_aninhamento():
    # Um único grupo aninhado é retornado inteiro, sem quebrar o aninhamento.
    assert separate_paren_groups('(()())') == ['(()())']


def test_r1_grupos_sem_espacos_entre_eles():
    # Grupos concatenados sem espaço devem ser separados corretamente.
    assert separate_paren_groups('()(())') == ['()', '(())']


def test_r1_ignora_espacos_dentro_dos_grupos():
    # Espaços internos a um grupo devem ser descartados do resultado.
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_ignora_espacos_no_inicio_e_fim():
    # Espaços antes e depois da entrada não devem gerar grupos ou alterar o resultado.
    assert separate_paren_groups('   () (())   ') == ['()', '(())']


def test_r1_ignora_multiplos_espacos_consecutivos():
    # Vários espaços consecutivos entre grupos não devem gerar entradas vazias.
    assert separate_paren_groups('()     ()') == ['()', '()']


def test_r1_grupos_nao_aninhados_entre_si_sao_separados():
    # Grupos de nível superior distintos devem aparecer como itens separados, na ordem original.
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']


def test_r1_aninhamento_profundo_preservado():
    # Aninhamentos profundos devem ser mantidos integralmente dentro do mesmo grupo.
    assert separate_paren_groups('((((()))))') == ['((((()))))']


# Valores-limite

def test_r1_entrada_vazia_retorna_lista_vazia():
    # Sem grupos na entrada, o resultado deve ser uma lista vazia.
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    # Uma entrada composta somente de espaços não contém grupos.
    assert separate_paren_groups('     ') == []


def test_r1_grupo_minimo_de_dois_caracteres():
    # O menor grupo balanceado possível é '()'.
    assert separate_paren_groups('()') == ['()']


def test_r1_muitos_grupos_pequenos():
    # Vários grupos mínimos consecutivos devem ser todos separados.
    assert separate_paren_groups('() () () ()') == ['()', '()', '()', '()']


def test_r1_resultado_nao_contem_espacos():
    # Cada grupo retornado deve conter apenas parênteses, sem espaços.
    resultado = separate_paren_groups('( ) (( )) (( )( ))')
    for grupo in resultado:
        assert ' ' not in grupo
</br>
