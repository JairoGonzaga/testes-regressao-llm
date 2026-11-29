import pytest
from alvo import separate_paren_groups


# R1: separa grupos balanceados de parênteses, ignorando espaços.

def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


def test_r1_grupo_unico_simples():
    assert separate_paren_groups('()') == ['()']


def test_r1_grupo_unico_com_espacos_internos_removidos():
    assert separate_paren_groups('( )') == ['()']


def test_r1_grupo_unico_aninhado_profundo():
    assert separate_paren_groups('((()))') == ['((()))']


def test_r1_grupos_consecutivos_sem_espacos():
    assert separate_paren_groups('()()') == ['()', '()']


def test_r1_grupos_separados_por_multiplos_espacos():
    assert separate_paren_groups('()    ()') == ['()', '()']


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert separate_paren_groups('   () (())   ') == ['()', '(())']


def test_r1_espacos_dentro_de_grupo_aninhado_sao_ignorados():
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_r1_tres_grupos_com_aninhamento_variado():
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']


# R1 (caminhos do laço): profundidade volta a zero apenas ao fechar o grupo externo.

def test_r1_grupo_com_filhos_internos_nao_fecha_antes_do_fim():
    # Profundidade passa por 1 várias vezes sem zerar até o parêntese final.
    assert separate_paren_groups('(()()())') == ['(()()())']


def test_r1_profundidade_zero_intermediaria_fecha_grupo_e_inicia_novo():
    assert separate_paren_groups('()(())') == ['()', '(())']


# R1 (entradas inválidas / desbalanceadas): comportamento atual do código.

def test_r1_parenteses_de_fechamento_sem_abertura_nao_geram_grupo():
    # depth fica negativo e nunca é igual a 0 por este caminho
    assert separate_paren_groups(')') == []


def test_r1_fechamento_extra_apos_grupo_valido_e_ignorado_no_resultado():
    # Após fechar o grupo, depth = -1; o segundo '(' leva a 0 e fecha ')' como '()'.
    assert separate_paren_groups('())') == ['()']


def test_r1_abertura_sem_fechamento_nao_gera_grupo():
    assert separate_paren_groups('(') == []


def test_r1_grupo_incompleto_no_final_e_descartado():
    assert separate_paren_groups('() ((') == ['()']


def test_r1_caracteres_que_nao_sao_parenteses_sao_ignorados_na_profundidade():
    # Apenas '(' e ')' alteram depth; outros caracteres não são anexados.
    assert separate_paren_groups('(a)') == ['()']


def test_r1_caracteres_nao_parenteses_nao_aparecem_no_resultado():
    assert separate_paren_groups('(x)(y)') == ['()', '()']


# R1 (valores-limite de profundidade): 0, 1 e 2 níveis.

def test_r1_limite_profundidade_um():
    assert separate_paren_groups('()') == ['()']


def test_r1_limite_profundidade_dois():
    assert separate_paren_groups('(())') == ['(())']


def test_r1_limite_profundidade_tres():
    assert separate_paren_groups('((()))') == ['((()))']


# R1 (entrada apenas de fechamentos): nenhum grupo é fechado com depth == 0.

def test_r1_apenas_fechamentos_retorna_lista_vazia():
    assert separate_paren_groups('))))') == []


# R1 (entrada apenas de aberturas): nenhum grupo é fechado.

def test_r1_apenas_aberturas_retorna_lista_vazia():
    assert separate_paren_groups('((((') == []


# R1 (tipo de retorno): sempre uma lista de strings.

def test_r1_retorno_e_lista_de_strings():
    resultado = separate_paren_groups('() (())')
    assert isinstance(resultado, list)
    assert all(isinstance(g, str) for g in resultado)


def test_r1_retorno_vazio_e_lista():
    resultado = separate_paren_groups('')
    assert isinstance(resultado, list)
    assert resultado == []
