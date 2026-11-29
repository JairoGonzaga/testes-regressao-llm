import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_unico_parentese_aberto_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_docstring_par_simples_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_docstring_par_aninhado_retorna_true():
    assert correct_bracketing("(()())") is True


def test_r1_docstring_fechamento_antes_de_abertura_retorna_false():
    assert correct_bracketing(")(()") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: entrada vazia (laço não executa, depth == 0)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: `if b == "("` verdadeiro (incremento de depth)
# ---------------------------------------------------------------------------

def test_r1_somente_abertura_unica_incrementa_depth_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_multiplas_aberturas_sem_fechamento_retorna_false():
    assert correct_bracketing("((((") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: `else` (qualquer caractere diferente de "(" decrementa depth)
# ---------------------------------------------------------------------------

def test_r1_somente_fechamento_retorna_false_por_depth_negativo():
    assert correct_bracketing(")") is False


def test_r1_fechamento_isolado_apos_par_retorna_false():
    assert correct_bracketing("())") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: `if depth < 0` verdadeiro (retorno antecipado False)
# ---------------------------------------------------------------------------

def test_r1_depth_negativo_no_meio_retorna_false_antecipadamente():
    # depth vai a -1 logo no início; o retorno ocorre antes de processar o resto
    assert correct_bracketing(")()()") is False


def test_r1_depth_negativo_com_saldo_final_zero_ainda_retorna_false():
    # depth final seria 0, mas o retorno antecipado por depth < 0 prevalece
    assert correct_bracketing("())(") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: `if depth < 0` falso (depth nunca fica negativo)
# ---------------------------------------------------------------------------

def test_r1_depth_nunca_negativo_com_saldo_zero_retorna_true():
    assert correct_bracketing("(())") is True


def test_r1_depth_nunca_negativo_mas_saldo_positivo_retorna_false():
    assert correct_bracketing("(()") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: retorno final `depth == 0` verdadeiro e falso
# ---------------------------------------------------------------------------

def test_r1_saldo_final_zero_retorna_true():
    assert correct_bracketing("()()") is True


def test_r1_saldo_final_positivo_retorna_false():
    assert correct_bracketing("(()))(") is False


def test_r1_saldo_final_positivo_pequeno_retorna_false():
    assert correct_bracketing("(()(") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de profundidade
# ---------------------------------------------------------------------------

def test_r1_profundidade_um_par_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_profundidade_zero_no_limite_retorna_true():
    # depth atinge 0 exatamente no fim, sem ir abaixo
    assert correct_bracketing("(())()") is True


def test_r1_profundidade_menos_um_no_limite_retorna_false():
    # depth atinge -1 exatamente no limite
    assert correct_bracketing("(()))") is False


def test_r1_profundidade_grande_balanceada_retorna_true():
    entrada = "(" * 500 + ")" * 500
    assert correct_bracketing(entrada) is True


def test_r1_profundidade_grande_desbalanceada_retorna_false():
    entrada = "(" * 500 + ")" * 499
    assert correct_bracketing(entrada) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / caracteres fora do alfabeto "(" e ")"
# (o código trata qualquer caractere que não seja "(" como fechamento)
# ---------------------------------------------------------------------------

def test_r1_caractere_invalido_e_tratado_como_fechamento_retorna_false():
    # "a" é tratado como ")" → depth negativo
    assert correct_bracketing("a") is False


def test_r1_espaco_tratado_como_fechamento():
    assert correct_bracketing("( )") is False


def test_r1_caractere_invalido_apos_par_completo_retorna_false():
    assert correct_bracketing("()x") is False


def test_r1_caracteres_invalidos_compensados_por_abertura_retornam_true():
    # "x" conta como fechamento, "(" como abertura: "(x" → depth 0
    assert correct_bracketing("(x") is True


def test_r1_colchete_tratado_como_fechamento():
    assert correct_bracketing("[]") is False


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_lista_de_caracteres_funciona_como_iteravel():
    assert correct_bracketing(["(", ")"]) is True
