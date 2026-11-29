import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring
def test_r1_unico_abre_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_aninhado_balanceado_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing("><<>") is False


# R1 — Valores-limite e casos adicionais derivados da regra
def test_r1_string_vazia_retorna_true():
    # Sem brackets abertos, todos (nenhum) estão fechados.
    assert correct_bracketing("") is True


def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(">") is False


def test_r1_multiplos_fechamentos_sem_abertura_retorna_false():
    assert correct_bracketing(">>") is False


def test_r1_multiplas_aberturas_sem_fechamento_retorna_false():
    assert correct_bracketing("<<") is False


def test_r1_abertura_faltando_no_final_retorna_false():
    assert correct_bracketing("<><") is False


def test_r1_fechamento_extra_no_final_retorna_false():
    assert correct_bracketing("<>>") is False


def test_r1_sequencia_de_pares_retorna_true():
    assert correct_bracketing("<><><>") is True


def test_r1_aninhamento_profundo_balanceado_retorna_true():
    assert correct_bracketing("<<<>>>") is True


def test_r1_fechamento_antes_de_abertura_em_sequencia_retorna_false():
    assert correct_bracketing("<><>><") is False
