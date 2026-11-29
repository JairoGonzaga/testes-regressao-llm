"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual do código em produção. Qualquer mudança futura
que altere esses resultados deve fazer os testes falharem.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_abre_sem_fecha_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_docstring_exemplo_par_simples_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_docstring_exemplo_aninhado_retorna_true():
    assert correct_bracketing("(()())") is True


def test_r1_docstring_exemplo_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing(")(()") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do if (b == "(") e do else (qualquer outro caractere)
# ---------------------------------------------------------------------------

def test_r1_if_abre_incrementa_depth_e_fecha_zera():
    # Um "(" seguido de ")" percorre o ramo if e depois o else.
    assert correct_bracketing("()") is True


def test_r1_else_fecha_sem_abertura_retorna_false():
    # Primeiro caractere cai no else: depth = -1 < 0 -> False.
    assert correct_bracketing(")") is False




# ---------------------------------------------------------------------------
# R1 — Retorno antecipado: if depth < 0 -> return False
# ---------------------------------------------------------------------------

def test_r1_depth_negativo_no_meio_retorna_false_mesmo_com_saldo_final_zero():
    # Saldo final seria 0, mas o prefixo ")(" já fica negativo.
    assert correct_bracketing(")(") is False


def test_r1_depth_exatamente_zero_nao_dispara_retorno_antecipado():
    # depth == 0 não é < 0: a execução continua até o fim.
    assert correct_bracketing("()()") is True


def test_r1_depth_exatamente_menos_um_dispara_retorno_antecipado():
    # Valor-limite: depth passa de 0 para -1 exatamente no último caractere.
    assert correct_bracketing("())") is False


def test_r1_depth_um_positivo_nao_dispara_retorno_antecipado():
    # Valor-limite do outro lado: depth 1 não é < 0.
    assert correct_bracketing("(") is False  # termina com depth 1 != 0


# ---------------------------------------------------------------------------
# R1 — Retorno final: return depth == 0
# ---------------------------------------------------------------------------

def test_r1_retorno_final_true_quando_depth_zero():
    assert correct_bracketing("(())") is True


def test_r1_retorno_final_false_quando_depth_positivo():
    assert correct_bracketing("(()") is False


def test_r1_retorno_final_false_quando_depth_positivo_com_varios_abertos():
    assert correct_bracketing("((((") is False


# ---------------------------------------------------------------------------
# R1 — Laço for: entradas vazias e de tamanho mínimo
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    # Laço não executa; depth == 0 -> True.
    assert correct_bracketing("") is True


def test_r1_string_tamanho_um_abertura_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_string_tamanho_um_fechamento_retorna_false():
    assert correct_bracketing(")") is False


def test_r1_string_tamanho_dois_par_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_string_tamanho_dois_invertido_retorna_false():
    assert correct_bracketing(")(") is False


# ---------------------------------------------------------------------------
# R1 — Padrões aninhados e sequenciais
# ---------------------------------------------------------------------------

def test_r1_pares_sequenciais_retornam_true():
    assert correct_bracketing("()()()") is True


def test_r1_aninhamento_profundo_retorna_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_aninhamento_profundo_desbalanceado_retorna_false():
    assert correct_bracketing("((((())))") is False


def test_r1_excesso_de_fechamento_no_fim_retorna_false():
    assert correct_bracketing("()())") is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / não tratadas explicitamente
# ---------------------------------------------------------------------------



def test_r1_entrada_nao_string_levanta_erro_por_iteracao():
    # Sem validação de tipo: um inteiro não é iterável.
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_none_levanta_erro():
    with pytest.raises(TypeError):
        correct_bracketing(None)
