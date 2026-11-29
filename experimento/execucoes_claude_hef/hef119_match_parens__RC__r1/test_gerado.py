import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_docstring_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Concatenação em ambas as ordens (caminho S1 e caminho S2 do código)
# ---------------------------------------------------------------------------

def test_r1_yes_quando_somente_ordem_original_e_boa():
    # S1 = '(' + ')' = '()' é boa; S2 = ')(' não é boa
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_yes_quando_somente_ordem_invertida_e_boa():
    # S1 = ')(' não é boa; S2 = '(' + ')' = '()' é boa
    assert match_parens([')', '(']) == 'Yes'


def test_r1_yes_quando_ambas_ordens_sao_boas():
    # S1 = '()()' e S2 = '()()' são boas
    assert match_parens(['()', '()']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 - Casos em que nenhuma ordem produz string boa
# ---------------------------------------------------------------------------

def test_r1_no_apenas_fechamentos():
    assert match_parens([')', ')']) == 'No'


def test_r1_no_apenas_aberturas():
    assert match_parens(['(', '(']) == 'No'


def test_r1_no_contagem_desbalanceada_mais_aberturas():
    # total de '(' = 3, total de ')' = 1 -> nunca balanceia
    assert match_parens(['(((', ')']) == 'No'


def test_r1_no_contagem_desbalanceada_mais_fechamentos():
    assert match_parens(['(', '))']) == 'No'


def test_r1_no_ordem_inviavel_mesmo_com_contagem_igual():
    # ')(' + '(' ... ambas combinações: ')((' e '(()' ... contagem 2 vs 1 -> No
    assert match_parens([')(', '(']) == 'No'


def test_r1_no_fechamento_antes_da_abertura_em_todas_ordens():
    # ')' + '()' = ')()' (val<0 no início); '()' + ')' = '())' (val<0 no fim)
    assert match_parens([')', '()']) == 'No'


# ---------------------------------------------------------------------------
# Caminho do check(): laço vazio e val == 0 no final (caso de strings vazias)
# ---------------------------------------------------------------------------

def test_r1_yes_strings_vazias():
    # check('') -> laço não executa, val == 0 -> True
    assert match_parens(['', '']) == 'Yes'


def test_r1_yes_uma_string_vazia_outra_balanceada():
    assert match_parens(['', '()']) == 'Yes'


def test_r1_yes_uma_string_vazia_outra_balanceada_invertida():
    assert match_parens(['()', '']) == 'Yes'


def test_r1_no_uma_string_vazia_outra_desbalanceada():
    assert match_parens(['', '(']) == 'No'


def test_r1_no_uma_string_vazia_outra_so_fecha():
    assert match_parens(['', ')']) == 'No'


# ---------------------------------------------------------------------------
# Valores-limite de val (check): val < 0 disparado exatamente na transição
# ---------------------------------------------------------------------------

def test_r1_limite_val_zero_exatamente_no_fim():
    # '()' -> val passa 1, 0 ; nunca negativo ; final 0 -> True
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_limite_val_negativo_no_primeiro_caractere():
    # ')' -> val = -1 imediatamente -> False; ')' + '(' ordem alternativa '()' -> True
    assert match_parens([')', '(']) == 'Yes'


def test_r1_limite_val_fica_em_zero_nao_negativo_no_meio():
    # '()()' -> val: 1,0,1,0 nunca < 0
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_limite_val_negativo_logo_apos_zero():
    # '())' -> val: 1,0,-1 -> False ; ')()' -> val -1 -> False
    assert match_parens(['())', '']) == 'No'


def test_r1_limite_val_final_positivo_quando_so_abre_a_mais():
    # '(()' -> val final 1 -> False
    assert match_parens(['(()', '']) == 'No'




def test_r1_limite_uma_abertura_extra_nao_resolve_por_ordem():
    # '(' + '()' = '(()' -> final 1 ; '()' + '(' = '()(' -> final 1 -> No
    assert match_parens(['(', '()']) == 'No'




# ---------------------------------------------------------------------------
# R1 - Aninhamento e sequências mais longas
# ---------------------------------------------------------------------------

def test_r1_yes_aninhamento_separado_em_duas_strings():
    # '(((' + ')))' = '((()))'
    assert match_parens(['(((', ')))']) == 'Yes'


def test_r1_yes_aninhamento_com_ordem_invertida():
    assert match_parens([')))', '(((']) == 'Yes'


def test_r1_yes_alternancia_longa():
    assert match_parens(['()()()', '()()()']) == 'Yes'


def test_r1_no_alternancia_longa_com_um_fechamento_a_mais():
    assert match_parens(['()()()', ')']) == 'No'


# ---------------------------------------------------------------------------
# Entradas inválidas (o código não as trata explicitamente)
# ---------------------------------------------------------------------------

def test_r1_entrada_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        match_parens([])


def test_r1_entrada_lista_com_um_elemento_levanta_indexerror():
    with pytest.raises(IndexError):
        match_parens(['()'])


def test_r1_caracteres_invalidos_sao_tratados_como_fechamento():
    # Qualquer caractere diferente de '(' decrementa val no código atual
    # 'a' conta como ')': 'a' -> val -1 -> False; 'a' + '(' -> 'a(' -> val final 0? não:
    # 'a(' : -1 já negativo -> False ; '(a' : 1 então -1 -> 0 -> True
    assert match_parens(['a', '(']) == 'Yes'


def test_r1_caracteres_invalidos_nao_balanceados():
    assert match_parens(['x', 'y']) == 'No'
