"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual do código em produção. Se o comportamento mudar,
os testes devem falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (contrato original)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_um_abre_sem_fecha_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_docstring_exemplo_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_docstring_exemplo_aninhado_e_sequencial_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_docstring_exemplo_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing("><<>") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do `if depth < 0: return False` (fechamento sem abertura)
# ---------------------------------------------------------------------------

def test_r1_fechamento_sem_abertura_unico_retorna_false():
    # depth vai a -1 na primeira iteração
    assert correct_bracketing(">") is False


def test_r1_fechamento_extra_apos_par_retorna_false():
    # depth: 1, 0, -1 -> retorno antecipado False
    assert correct_bracketing("<>>") is False


def test_r1_fechamento_no_meio_depois_de_abrir_mais_retorna_false():
    # depth: 1, 0, -1 (no meio da cadeia), mesmo havendo abertura depois
    assert correct_bracketing("><") is False


def test_r1_fechamento_negativo_seguido_de_abertura_retorna_false():
    # depth fica negativo antes da abertura posterior; retorno antecipado
    assert correct_bracketing(">><<") is False


def test_r1_profundidade_negativa_nao_se_recupera_retorna_false():
    # depth: -1, 0, 1, 0 -> mesmo voltando a zero, já houve retorno False
    assert correct_bracketing("><><") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do `return depth == 0` com depth > 0 (abertura sem fechamento)
# ---------------------------------------------------------------------------

def test_r1_somente_aberturas_retorna_false():
    assert correct_bracketing("<<<") is False


def test_r1_aberturas_excedentes_no_final_retorna_false():
    # depth termina em 1
    assert correct_bracketing("<><") is False


def test_r1_aberturas_excedentes_com_aninhamento_retorna_false():
    # depth termina em 2
    assert correct_bracketing("<<><") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do `return depth == 0` com depth == 0 (True)
# ---------------------------------------------------------------------------

def test_r1_par_isolado_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_dois_pares_sequenciais_retorna_true():
    assert correct_bracketing("<><>") is True


def test_r1_dois_pares_aninhados_retorna_true():
    assert correct_bracketing("<<>>") is True


def test_r1_aninhamento_profundo_retorna_true():
    assert correct_bracketing("<<<>>>") is True


def test_r1_mistura_aninhado_e_sequencial_retorna_true():
    assert correct_bracketing("<<><>>") is True


# ---------------------------------------------------------------------------
# R1 — Limites de profundidade (valores-limite de depth == 0 e depth < 0)
# ---------------------------------------------------------------------------

def test_r1_limite_depth_zero_no_meio_permite_continuar():
    # depth volta a 0 no meio e a cadeia continua válida
    assert correct_bracketing("<><><>") is True


def test_r1_limite_depth_um_antes_de_fechar_retorna_false():
    # depth == 1 ao final: falta exatamente um fechamento
    assert correct_bracketing("<") is False


def test_r1_limite_depth_menos_um_exato_retorna_false():
    # primeiro fechamento leva depth exatamente a -1
    assert correct_bracketing(">") is False


# ---------------------------------------------------------------------------
# R1 — Entradas vazias e não-canônicas
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    # laço não executa; depth == 0
    assert correct_bracketing("") is True


def test_r1_caracteres_que_nao_sao_abertura_sao_tratados_como_fechamento():
    # o código trata qualquer caractere diferente de "<" como fechamento
    assert correct_bracketing("a") is False


def test_r1_caractere_nao_bracket_fecha_par_aberto():
    # "x" conta como fechamento: "<x" equivale a "<>"
    assert correct_bracketing("<x") is True


def test_r1_espacos_sao_tratados_como_fechamento():
    # " " é diferente de "<", logo decrementa depth
    assert correct_bracketing(" ") is False


def test_r1_espaco_entre_abertura_e_fechamento_ainda_fecha():
    assert correct_bracketing("< >") is True


def test_r1_caractere_fechamento_maiusculo_nao_bracket_fecha():
    assert correct_bracketing("<Z") is True


def test_r1_aceita_string_ja_com_caracteres_mistos_nao_canonicos():
    # "<<x>y>" -> depth: 1,2,1,0,-1 -> False (y leva a -1)
    assert correct_bracketing("<<x>y>") is False


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a caixa e a símbolos parecidos
# ---------------------------------------------------------------------------

def test_r1_parenteses_nao_sao_abertura_sao_fechamento():
    # "(" não é "<", então decrementa depth
    assert correct_bracketing("(") is False


def test_r1_par_de_parenteses_puro_retorna_false():
    # "()" -> depth: -1 na primeira iteração
    assert correct_bracketing("()") is False


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada inválidos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_lista_de_strings_iteravel_retorna_resultado_por_elemento():
    # o código itera sobre a entrada; lista com "<" e ">" funciona
    assert correct_bracketing(["<", ">"]) is True


def test_r1_lista_com_elemento_nao_string_comparado_por_igualdade():
    # elemento inteiro não é igual a "<", então decrementa depth
    assert correct_bracketing([1]) is False
