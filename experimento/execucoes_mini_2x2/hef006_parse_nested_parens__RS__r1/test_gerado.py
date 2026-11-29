import pytest
from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Profundidade máxima de aninhamento de cada grupo separado por espaços
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_exemplo_docstring_valores_separados_ao_fazer_split():
    # Os grupos são separados por espaço; a ordem de saída segue a ordem de entrada
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_grupo_unico_dois_niveis():
    assert parse_nested_parens('(()())') == [2]


def test_r1_grupo_unico_tres_niveis():
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_unico_um_nivel():
    assert parse_nested_parens('()') == [1]


def test_r1_profundidade_seis_niveis():
    assert parse_nested_parens('(((((())))))') == [6]


# ---------------------------------------------------------------------------
# R1 — Caminho do if c == '(' (incremento de profundidade e atualização do máximo)
# ---------------------------------------------------------------------------

def test_r1_abre_parenteses_incrementa_profundidade_sem_fechar():
    # Somente aberturas: profundidade máxima igual ao número de '('
    assert parse_nested_parens('(((') == [3]


def test_r1_abertura_unica():
    assert parse_nested_parens('(') == [1]


def test_r1_max_depth_nao_diminui_ao_fechar():
    # Após atingir o pico, fechar não reduz o máximo registrado
    assert parse_nested_parens('((())()') == [3]


def test_r1_max_depth_atualizado_no_pico_intermediario():
    # Pico no meio da sequência
    assert parse_nested_parens('()(()(()))') == [3]


# ---------------------------------------------------------------------------
# R1 — Caminho do else (fechamento: decremento de profundidade)
# ---------------------------------------------------------------------------

def test_r1_fechamento_decrementa_profundidade():
    # Fechamentos sem aberturas prévias geram profundidade negativa,
    # mas o máximo permanece 0 (valor inicial)
    assert parse_nested_parens(')') == [0]


def test_r1_multiplos_fechamentos_sem_abertura_retornam_zero():
    assert parse_nested_parens('))))') == [0]


def test_r1_fechamento_seguido_de_abertura_com_profundidade_negativa():
    # Profundidade vai a -1 e depois sobe para 0 e 1; o máximo é 1
    assert parse_nested_parens(')()') == [1]


def test_r1_profundidade_negativa_nao_altera_maximo():
    # ')))' seguido de '(()' : profundidade cai para -3, depois sobe a 1 e 2
    assert parse_nested_parens(')))(()') == [2]


# ---------------------------------------------------------------------------
# R1 — Valores-limite: string vazia e separadores
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    # split(' ') gera strings vazias que o filtro 'if x' descarta
    assert parse_nested_parens('  (()) ()  ') == [2, 1]


def test_r1_espacos_multiplos_entre_grupos_sao_ignorados():
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_um_espaco_entre_grupos():
    assert parse_nested_parens('() ()') == [1, 1]


def test_r1_grupo_vazio_entre_espacos_e_descartado():
    # Duplo espaço produz elemento vazio que é filtrado
    assert parse_nested_parens('(()) () (())') == [2, 1, 2]


# ---------------------------------------------------------------------------
# R1 — Caracteres não parênteses (comportamento atual: tratados como fechamento)
# ---------------------------------------------------------------------------

def test_r1_caractere_invalido_tratado_como_fechamento():
    # 'a' cai no else e decrementa a profundidade
    assert parse_nested_parens('(a)') == [1]


def test_r1_letra_sozinha_retorna_zero():
    assert parse_nested_parens('x') == [0]


def test_r1_tabulacao_nao_e_separador():
    # '\t' não é separador (split usa apenas ' '); o grupo inteiro é um elemento
    # Caracteres não '(' decrementam a profundidade
    assert parse_nested_parens('(()\t())') == [2]


def test_r1_quebra_de_linha_nao_e_separador():
    assert parse_nested_parens('(())\n()') == [2]


# ---------------------------------------------------------------------------
# R1 — Retorno: tipo e comprimento da lista
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(parse_nested_parens('()'), list)


def test_r1_retorno_contem_inteiros():
    resultado = parse_nested_parens('(()) ()')
    assert all(isinstance(v, int) for v in resultado)


def test_r1_quantidade_de_elementos_igual_ao_numero_de_grupos_nao_vazios():
    assert len(parse_nested_parens('(()) () ((()))')) == 3


def test_r1_ordem_dos_resultados_preservada():
    assert parse_nested_parens('((())) () (())') == [3, 1, 2]


def test_r1_grupo_mais_profundo_no_fim():
    assert parse_nested_parens('() (((())))') == [1, 4]


# ---------------------------------------------------------------------------
# R1 — Casos combinados
# ---------------------------------------------------------------------------

def test_r1_todos_grupos_mesma_profundidade():
    assert parse_nested_parens('(()) (()) (())') == [2, 2, 2]


def test_r1_grupos_com_profundidades_crescentes():
    assert parse_nested_parens('() (()) ((())) (((())))') == [1, 2, 3, 4]


def test_r1_grupos_com_profundidades_decrescentes():
    assert parse_nested_parens('(((()))) ((())) (()) ()') == [4, 3, 2, 1]


def test_r1_grupo_com_fechamento_extra_no_meio():
    # Fechamento extra leva a -1 antes de reabrir; máximo continua 1
    assert parse_nested_parens('()) (())') == [1, 2]
