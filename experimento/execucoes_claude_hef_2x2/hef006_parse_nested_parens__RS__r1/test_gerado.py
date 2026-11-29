import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Profundidade máxima de aninhamento de cada grupo separado por espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_docstring_niveis_descritos():
    # (()()) tem dois níveis; ((())) tem três
    assert parse_nested_parens('(()())') == [2]
    assert parse_nested_parens('((()))') == [3]


# ---------------------------------------------------------------------------
# Caminho: string vazia / sem grupos (laço não executa, retorno vazio)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    # split(' ') gera strings vazias, filtradas por "if x"
    assert parse_nested_parens('   ') == []


def test_r1_espacos_multiplos_sao_ignorados():
    assert parse_nested_parens('()    (())') == [1, 2]


def test_r1_espaco_no_inicio_e_fim_sao_ignorados():
    assert parse_nested_parens(' () (()) ') == [1, 2]


# ---------------------------------------------------------------------------
# Caminho: grupo único (um parêntese, par simples, etc.)
# ---------------------------------------------------------------------------

def test_r1_par_simples_profundidade_um():
    assert parse_nested_parens('()') == [1]


def test_r1_um_unico_parentese_de_abertura():
    # Sem fechamento: depth fica em 1 e max_depth = 1
    assert parse_nested_parens('(') == [1]


def test_r1_um_unico_parentese_de_fechamento():
    # Ramo else: depth vai a -1, max_depth permanece 0
    assert parse_nested_parens(')') == [0]


# ---------------------------------------------------------------------------
# Caminho do if (c == '('): incremento e atualização de max_depth
# Caminho do else (c != '('): decremento, inclusive com caracteres inválidos
# ---------------------------------------------------------------------------

def test_r1_aninhamento_linear_profundo():
    assert parse_nested_parens('(((((((((())))))))))') == [10]


def test_r1_profundidade_cresce_e_decresce():
    # max_depth deve capturar o pico, não o valor final
    assert parse_nested_parens('(()())') == [2]
    assert parse_nested_parens('(()()()())') == [2]
    assert parse_nested_parens('((())())') == [3]


def test_r1_profundidade_aumenta_depois_de_recuo():
    # Depth volta a subir após fechar; o máximo é o maior pico
    assert parse_nested_parens('()((()))') == [3]


def test_r1_pico_no_meio_nao_no_final():
    assert parse_nested_parens('(((())))()') == [4]


def test_r1_fechamento_extra_nao_altera_maximo_ja_atingido():
    # ")" extra baixa depth abaixo de zero, max_depth mantém 2
    assert parse_nested_parens('(())))') == [2]


def test_r1_fechamento_antes_de_abertura_nao_reduz_maximo():
    # Depth negativo intermediário; max_depth só cresce com '('
    assert parse_nested_parens(')))((') == [2]


def test_r1_caractere_invalido_trata_como_fechamento():
    # Qualquer caractere diferente de '(' decrementa depth (ramo else)
    assert parse_nested_parens('(a)') == [1]
    assert parse_nested_parens('(x(y))') == [2]


def test_r1_caractere_invalido_isolado():
    assert parse_nested_parens('a') == [0]


def test_r1_caracteres_nao_parentese_em_grupo():
    # '[' e ']' também caem no ramo else
    assert parse_nested_parens('[(])') == [1]


# ---------------------------------------------------------------------------
# Valores-limite do max() e do laço por grupo
# ---------------------------------------------------------------------------

def test_r1_limite_max_depth_igual_depth_atual():
    # max(depth, max_depth) quando são iguais
    assert parse_nested_parens('()()') == [1]


def test_r1_limite_depth_um_abaixo_do_maximo():
    assert parse_nested_parens('(()') == [2]


def test_r1_grupo_com_muitos_pares_sequenciais():
    assert parse_nested_parens('()()()()()') == [1]


# ---------------------------------------------------------------------------
# Múltiplos grupos: ordem de saída preservada e independência entre grupos
# ---------------------------------------------------------------------------

def test_r1_ordem_dos_resultados_preservada():
    assert parse_nested_parens('((())) () (()) ') == [3, 1, 2]


def test_r1_grupos_nao_compartilham_estado():
    # depth/max_depth são reiniciados em cada grupo
    assert parse_nested_parens('((( ))') == [3, 1]
    assert parse_nested_parens('(((') == [3]
    assert parse_nested_parens('(( (())') == [2, 2]


def test_r1_grupo_profundo_seguido_de_raso():
    assert parse_nested_parens('(((((((()))))))) ()') == [8, 1]


def test_r1_muitos_grupos_mistos():
    entrada = '() (()) ((())) (((()))) ((((()))))'
    assert parse_nested_parens(entrada) == [1, 2, 3, 4, 5]


# ---------------------------------------------------------------------------
# Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_inteiros():
    resultado = parse_nested_parens('(()) ()')
    assert isinstance(resultado, list)
    assert all(isinstance(x, int) for x in resultado)


def test_r1_retorno_tamanho_igual_ao_numero_de_grupos():
    assert len(parse_nested_parens('() () ()')) == 3
