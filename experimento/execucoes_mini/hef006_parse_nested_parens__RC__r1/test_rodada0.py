import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Profundidade máxima de aninhamento por grupo separado por espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial da especificação
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_grupo_unico_dois_niveis():
    # (()()) tem dois níveis de aninhamento
    assert parse_nested_parens('(()())') == [2]


def test_r1_grupo_unico_tres_niveis():
    # ((())) tem três níveis de aninhamento
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_unico_um_nivel():
    assert parse_nested_parens('()') == [1]


def test_r1_multiplos_grupos_ordem_preservada():
    assert parse_nested_parens('() (()) ((()))') == [1, 2, 3]


def test_r1_ordem_invertida_preservada():
    assert parse_nested_parens('((())) (()) ()') == [3, 2, 1]


# ---------------------------------------------------------------------------
# R2 — Caminho do laço: incremento de profundidade ao encontrar '('
# ---------------------------------------------------------------------------

def test_r2_abre_parenteses_incrementa_profundidade():
    # Quatro aberturas seguidas => profundidade máxima 4
    assert parse_nested_parens('(((())))') == [4]


def test_r2_max_depth_atualizado_quando_depth_sobe_acima_do_maximo():
    # Sobe até 3, desce para 1, sobe para 2: máximo deve permanecer 3
    assert parse_nested_parens('((()))' + '()') == [3]
    assert parse_nested_parens('((())()())') == [3]


def test_r2_max_depth_nao_diminui_quando_depth_cai():
    # Profundidade cai depois do pico; o máximo continua sendo o pico
    assert parse_nested_parens('((())) ') == [3]


def test_r2_max_depth_igual_ao_depth_atual_nao_altera_resultado():
    # Dois grupos paralelos no mesmo nível: máximo permanece 1
    assert parse_nested_parens('()()()') == [1]


# ---------------------------------------------------------------------------
# R2 — Caminho do else: decremento de profundidade ao encontrar qualquer
#      caractere diferente de '(' (inclui ')')
# ---------------------------------------------------------------------------

def test_r2_fecha_parenteses_decrementa_profundidade():
    # Após fechar tudo, nova sequência deve partir do zero e não acumular
    assert parse_nested_parens('(()) ()') == [2, 1]


def test_r2_profundidade_pode_ficar_negativa_sem_afetar_maximo():
    # Caractere ')' sem abertura correspondente: depth fica negativo,
    # max_depth continua 0
    assert parse_nested_parens(')') == [0]


def test_r2_fechamentos_excedentes_depois_de_grupo_valido():
    # '())' : depth 1, depois 0, depois -1; máximo = 1
    assert parse_nested_parens('())') == [1]




def test_r2_caractere_outro_sem_abertura_decrementa_para_negativo():
    assert parse_nested_parens('a') == [0]


# ---------------------------------------------------------------------------
# R1 / Limites — divisão por espaço e filtragem de strings vazias (if x)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    # ''.split(' ') -> [''] ; filtro 'if x' remove o vazio
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_espacos_multiplos_entre_grupos_sao_ignorados():
    # Vários espaços geram strings vazias que o filtro remove
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_espaco_no_inicio_e_no_fim_sao_ignorados():
    assert parse_nested_parens('  (()) () ') == [2, 1]


def test_r1_grupo_vazio_entre_espacos_nao_gera_resultado():
    # Não há grupo vazio no resultado; apenas grupos não vazios
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_r1_tabulacao_nao_separa_grupos():
    # Apenas ' ' é separador; '\t' faz parte do grupo e conta como não-'('
    assert parse_nested_parens('(()\t())') == [2]


def test_r1_grupo_sem_parenteses_retorna_zero():
    # Um grupo não vazio composto só de caracteres não-'(' => máximo 0
    assert parse_nested_parens('abc') == [0]


def test_r1_grupo_apenas_fechamentos_retorna_zero():
    assert parse_nested_parens('))') == [0]


def test_r1_grupo_com_abertura_e_fechamento_desbalanceados():
    # '((' : profundidade máxima 2, sem fechar
    assert parse_nested_parens('((') == [2]
