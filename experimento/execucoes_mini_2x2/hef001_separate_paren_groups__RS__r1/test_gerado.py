import pytest
from alvo import separate_paren_groups


# R1: separação de grupos balanceados, ignorando espaços

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_um_unico_grupo_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_um_unico_grupo_com_espacos_internos_removidos():
    assert separate_paren_groups('( )') == ['()']


def test_r1_um_unico_grupo_aninhado():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_grupo_com_profundidade_maior_que_dois():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupos_consecutivos_sem_espaco():
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupos_consecutivos_com_espaco():
    assert separate_paren_groups('() ()') == ['()', '()']


def test_r1_grupos_separados_por_multiplos_espacos():
    assert separate_paren_groups('()    (())') == ['()', '(())']


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert separate_paren_groups('   () (())   ') == ['()', '(())']


def test_r1_tabs_e_quebras_de_linha_nao_sao_parenteses_e_sao_ignorados_pelo_fluxo():
    # Caracteres que não são '(' nem ')' não alteram profundidade nem são anexados
    assert separate_paren_groups('(\t)\n(())') == ['()', '(())']


def test_r1_grupo_profundo_com_irmaos_internos():
    assert separate_paren_groups('(()())') == ['(()())']


def test_r1_varios_grupos_mistos():
    assert separate_paren_groups('(()()) ((())) () ((())()())') == [
        '(()())', '((()))', '()', '((())()())'
    ]


# R1 (limites da condição current_depth == 0)

def test_r1_profundidade_nunca_zera_produz_lista_vazia():
    # Sem fechamento que leve a profundidade a zero, nada é emitido
    assert separate_paren_groups('((') == []


def test_r1_grupo_incompleto_no_fim_nao_e_emitido():
    # Último grupo não fecha: é descartado pelo código atual
    assert separate_paren_groups('() ((') == ['()']


def test_r1_grupo_incompleto_no_meio_engole_grupos_seguintes_ate_fechar():
    # Profundidade nunca volta a zero antes do fim, então é tudo um grupo
    assert separate_paren_groups('(() ()') == []


def test_r1_profundidade_zera_apenas_uma_vez_por_grupo():
    assert separate_paren_groups('(()())') == ['(()())']


# Entradas inválidas / desbalanceadas (comportamento atual)

def test_r1_fecha_parenteses_sem_abertura_gera_profundidade_negativa_e_nao_emite():
    # Profundidade cai para -1 e nunca é 0 novamente após isso no primeiro caso
    assert separate_paren_groups(')') == []


def test_r1_fechamento_extra_apos_grupo_valido_nao_emite_nova_string():
    # Após ')' extra a profundidade é -1, então '(' seguinte leva a 0 e não a 1
    assert separate_paren_groups('()) (') == ['()']


def test_r1_profundidade_negativa_seguida_de_abertura_retorna_a_zero_e_emite():
    # '())' -> profundidade passa de 0 a -1; depois '(' -> 0 emite string acumulada
    assert separate_paren_groups(')(') == [')(']


def test_r1_caracteres_nao_parenteses_sao_anexados_se_nao_forem_espacos():
    # O código só trata '(' e ')'; outros caracteres são ignorados
    assert separate_paren_groups('(a)') == []


def test_r1_letras_entre_parenteses_nao_entram_no_resultado():
    assert separate_paren_groups('(a)(b)') == []


# Limite entre current_depth == 0 e != 0 (cada lado da comparação)

def test_r1_limite_depth_1_para_0_emite_grupo():
    assert separate_paren_groups('()') == ['()']


def test_r1_limite_depth_2_para_1_nao_emite():
    assert separate_paren_groups('(()') == []


def test_r1_limite_depth_0_para_1_nao_emite_ainda():
    assert separate_paren_groups('(') == []


def test_r1_limite_depth_1_para_2_nao_emite():
    assert separate_paren_groups('((') == []


# Ramos de if/elif/else (c == '(' , c == ')', outros)

def test_r1_ramo_abertura_incrementa_profundidade():
    assert separate_paren_groups('(') == []


def test_r1_ramo_fechamento_decrementa_profundidade():
    assert separate_paren_groups('()') == ['()']


def test_r1_ramo_outro_caractere_nao_altera_profundidade_nem_acumulador():
    assert separate_paren_groups('x') == []


def test_r1_ramo_outro_caractere_entre_grupos_nao_aparece_no_resultado():
    assert separate_paren_groups('()x()') == ['()', '()']


# Consistência de reset do acumulador (clear)

def test_r1_acumulador_reinicia_apos_cada_grupo_emitido():
    assert separate_paren_groups('()(())()') == ['()', '(())', '()']


def test_r1_acumulador_nao_vaza_conteudo_entre_grupos():
    resultado = separate_paren_groups('(()) ()')
    assert resultado == ['(())', '()']
    assert '(())()' not in resultado


# Ordem de saída

def test_r1_ordem_de_saida_preserva_ordem_de_aparicao():
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']


# Tipos de retorno

def test_r1_retorno_e_lista():
    assert isinstance(separate_paren_groups('()'), list)


def test_r1_elementos_do_retorno_sao_strings():
    resultado = separate_paren_groups('() (())')
    assert all(isinstance(g, str) for g in resultado)


def test_r1_retorno_vazio_e_lista_vazia_e_nao_none():
    resultado = separate_paren_groups('')
    assert resultado is not None
    assert resultado == []


# Entradas de tipo inválido (comportamento atual: a função itera a string)

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        separate_paren_groups(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        separate_paren_groups(123)


def test_r1_entrada_lista_de_strings_nao_levanta_erro_e_processa_elementos_como_caracteres():
    # Itera sobre a lista; elementos não são '(' nem ')' exatamente, então nada é emitido
    assert separate_paren_groups(['()', '()']) == []
