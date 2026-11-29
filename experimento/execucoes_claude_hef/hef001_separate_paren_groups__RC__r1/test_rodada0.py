import pytest
from alvo import separate_paren_groups


# R1 — Separação de grupos balanceados, ignorando espaços

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_somente_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_um_unico_par_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_par_com_espacos_internos():
    assert separate_paren_groups('( )') == ['()']


def test_r1_grupos_sem_espacos_entre_eles():
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupos_com_espacos_entre_eles():
    assert separate_paren_groups('() ()') == ['()', '()']


def test_r1_grupo_aninhado_unico_nao_e_separado():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_grupo_aninhado_profundo_unico():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_espacos_no_meio_de_grupo_aninhado_sao_removidos():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert separate_paren_groups('   ()()   ') == ['()', '()']


def test_r1_tabs_e_quebras_de_linha_nao_sao_parenteses_e_sao_ignorados():
    # Caracteres que não são '(' nem ')' não alteram profundidade nem são armazenados
    assert separate_paren_groups('(\t)\n()') == ['()', '()']


def test_r1_grupos_aninhados_consecutivos_mistos():
    assert separate_paren_groups('(()) ((()))') == ['(())', '((()))']


# Caminho: c == '(' (ramo do if)

def test_caminho_abre_parenteses_incrementa_profundidade():
    # Um '(' sozinho nunca fecha o grupo; nada é retornado
    assert separate_paren_groups('(') == []


def test_caminho_varios_abertos_sem_fechar_nao_retorna_nada():
    assert separate_paren_groups('((((') == []


# Caminho: c == ')' (ramo do elif)

def test_caminho_fecha_parenteses_sem_abertura_gera_profundidade_negativa():
    # Profundidade vai a -1, não é 0, então nenhum grupo é emitido
    assert separate_paren_groups(')') == []


def test_caminho_fecha_sem_abertura_depois_de_grupo_valido():
    # '()' fecha em profundidade 0 e é emitido; o ')' extra leva a -1 e não emite
    assert separate_paren_groups('()) ') == ['()']


# Caminho: current_depth == 0 (ramo verdadeiro e falso)

def test_caminho_depth_zero_emite_grupo():
    assert separate_paren_groups('()') == ['()']


def test_caminho_depth_diferente_de_zero_nao_emite_grupo():
    # Depois de '(()' a profundidade é 1; o grupo ainda não fechou
    assert separate_paren_groups('(()') == []


def test_caminho_depth_volta_a_zero_apenas_no_fechamento_externo():
    assert separate_paren_groups('(()())') == ['(()())']


# Caminho: caractere que não é parêntese (nenhum ramo do if/elif)

def test_caminho_caracteres_nao_parenteses_sao_ignorados():
    assert separate_paren_groups('a()b') == ['()']


def test_caminho_somente_caracteres_nao_parenteses():
    assert separate_paren_groups('abc') == []


def test_caminho_digitos_e_simbolos_sao_ignorados():
    assert separate_paren_groups('1(2)3[4]{5}') == ['()']


# Limite: profundidade exatamente 0 vs 1 vs -1

def test_limite_profundidade_um_nao_fecha():
    assert separate_paren_groups('(') == []


def test_limite_profundidade_zero_fecha():
    assert separate_paren_groups('()') == ['()']




# Entradas inválidas / desbalanceadas

def test_entrada_invalida_parenteses_nao_fechados_no_final_sao_descartados():
    # O grupo '()' é emitido; o '(' final nunca fecha e é descartado
    assert separate_paren_groups('()(') == ['()']


def test_entrada_invalida_fechamento_extra_no_meio():
    # '(' sobe a 1, ')' desce a 0 (emite '()'), ')' desce a -1 (não emite),
    # depois '(' sobe a 0 e ')' desce a -1... o resultado observado é ['()']
    assert separate_paren_groups('())()') == ['()']


def test_entrada_invalida_somente_fechamentos():
    assert separate_paren_groups('))))') == []


def test_entrada_invalida_nao_tipo_string_levanta_erro():
    with pytest.raises(TypeError):
        separate_paren_groups(None)




# Tipo de retorno

def test_retorno_e_lista_de_strings():
    resultado = separate_paren_groups('()()')
    assert isinstance(resultado, list)
    assert all(isinstance(g, str) for g in resultado)


def test_retorno_nao_contem_espacos():
    resultado = separate_paren_groups('( ) (( )) (( )( ))')
    assert all(' ' not in g for g in resultado)
