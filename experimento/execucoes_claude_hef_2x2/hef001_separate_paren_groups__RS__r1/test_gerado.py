import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados, ignorando espaços.

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_um_unico_par_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_par_com_espacos_internos():
    assert separate_paren_groups('(   )') == ['()']


def test_r1_espacos_entre_parenteses_sao_ignorados():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_grupos_consecutivos_sem_espaco():
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupos_consecutivos_com_espacos():
    assert separate_paren_groups('() ()') == ['()', '()']


def test_r1_grupo_aninhado_profundo_e_unico():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupo_aninhado_mantem_estrutura_interna():
    assert separate_paren_groups('(()())') == ['(()())']


def test_r1_multiplos_grupos_com_profundidades_variadas():
    assert separate_paren_groups('(()) ((())) ()') == ['(())', '((()))', '()']


def test_r1_grupos_nao_aninhados_entre_si_mesmo_com_espacos():
    assert separate_paren_groups('  ( )   (( ))  ') == ['()', '(())']


# R1 (valores-limite da profundidade: current_depth == 0 e transições 0->1 e 1->0)

def test_r1_limite_profundidade_zero_so_fecha_grupo_quando_volta_a_zero():
    # Profundidade vai 1 -> 2 -> 1 -> 0: o grupo só é emitido ao atingir 0.
    assert separate_paren_groups('(())') == ['(())']


def test_r1_limite_profundidade_nunca_chega_a_zero_nao_emite_grupo():
    # Profundidade termina em 1: nada é emitido.
    assert separate_paren_groups('(()') == []


def test_r1_limite_profundidade_um_para_zero_emite_grupo_imediato():
    assert separate_paren_groups('(')  == []
    assert separate_paren_groups('()') == ['()']


# Entradas inválidas / desbalanceadas (comportamento atual do código)

def test_r1_fechamento_sem_abertura_gera_profundidade_negativa_e_nao_emite():
    # current_depth vai para -1 e nunca retorna a 0 => nada é emitido.
    assert separate_paren_groups(')') == []


def test_r1_fechamento_extra_apos_grupo_valido_nao_emite_o_extra():
    # '())' : primeiro '()' emitido, depois ')' leva a -1, nada mais emitido.
    assert separate_paren_groups('())') == ['()']


def test_r1_abertura_nao_fechada_no_final_descarta_conteudo():
    assert separate_paren_groups('() ((') == ['()']


def test_r1_so_aberturas_retorna_lista_vazia():
    assert separate_paren_groups('(((') == []


def test_r1_so_fechamentos_retorna_lista_vazia():
    assert separate_paren_groups(')))') == []


def test_r1_caracteres_que_nao_sao_parenteses_sao_ignorados_por_completo():
    # Qualquer caractere diferente de '(' ')' é descartado (nem espaço nem texto são copiados).
    assert separate_paren_groups('a(b)c') == ['()']


def test_r1_caracteres_nao_parenteses_nao_alteram_profundidade():
    assert separate_paren_groups('(x(y)z)') == ['(())']


def test_r1_tabs_e_quebras_de_linha_sao_descartados():
    assert separate_paren_groups('(\t)\n(())') == ['()', '(())']


def test_r1_entrada_com_fechamento_extra_no_meio_perde_sincronia():
    # '(()))()' : '(())' emitido, ')' vira -1, '()' seguinte não é emitido
    # (profundidade nunca volta a 0 a partir de -1 com '(' seguido de ')' -> 0 apenas após '()').
    assert separate_paren_groups('(()))()') == ['(())', '()']
