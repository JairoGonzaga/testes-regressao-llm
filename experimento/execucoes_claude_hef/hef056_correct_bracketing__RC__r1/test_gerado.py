"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual da função. Se alguma mudança futura alterar
esses resultados, o teste correspondente deve falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Retorna True se e somente se cada "<" tem um ">" correspondente
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_um_abre_sem_fecha():
    assert correct_bracketing("<") is False


def test_r1_exemplo_docstring_par_simples():
    assert correct_bracketing("<>") is True


def test_r1_exemplo_docstring_aninhados_e_sequenciais():
    assert correct_bracketing("<<><>>") is True


def test_r1_exemplo_docstring_fecha_antes_de_abrir():
    assert correct_bracketing("><<>") is False


# Caminho: string vazia -> laço não executa, depth == 0 -> True
def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# Caminho: apenas fechamentos -> depth < 0 na primeira iteração -> False
def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(">") is False


def test_r1_apenas_fechamentos_multiplos_retorna_false():
    assert correct_bracketing(">>>") is False


# Caminho: apenas aberturas -> depth > 0 ao final -> False
def test_r1_apenas_aberturas_retorna_false():
    assert correct_bracketing("<<<") is False


# Valores-limite de depth == 0 (ramo "depth < 0" não dispara; retorno depth == 0)
@pytest.mark.parametrize("entrada", ["<>", "<><>", "<<>>", "<<><>>", "<><><>"])
def test_r1_depth_zero_ao_final_retorna_true(entrada):
    assert correct_bracketing(entrada) is True


# Valor-limite: depth == -1 (exatamente abaixo de zero) -> False
def test_r1_depth_menos_um_no_meio_retorna_false():
    assert correct_bracketing("><") is False


def test_r1_depth_zero_com_fechamento_extra_no_fim_retorna_false():
    # sobe a 1, desce a 0, desce a -1 -> False
    assert correct_bracketing("<>>") is False


def test_r1_depth_zero_mas_com_fechamento_antes_retorna_false():
    # desce a -1 logo no início, mesmo que o total feche em zero
    assert correct_bracketing("><") is False


# Valor-limite: depth == 1 ao final (um abre sem fecha) -> False


# Valor-limite: depth nunca negativo, mas final > 0 -> False
def test_r1_depth_positivo_sem_negativos_retorna_false():
    assert correct_bracketing("<><<") is False


# Aninhamento profundo válido
def test_r1_aninhamento_profundo_valido_retorna_true():
    assert correct_bracketing("<" * 50 + ">" * 50) is True


def test_r1_aninhamento_profundo_invalido_retorna_false():
    assert correct_bracketing("<" * 50 + ">" * 49) is False


# ---------------------------------------------------------------------------
# R1 — Ramo "else" (qualquer caractere que não seja "<" decrementa depth)
# ---------------------------------------------------------------------------

# O código trata qualquer caractere diferente de "<" como fechamento.
@pytest.mark.parametrize("caractere", [">", "a", " ", "1", "]", ")"])
def test_r1_caractere_nao_abertura_e_tratado_como_fechamento(caractere):
    assert correct_bracketing(caractere) is False


def test_r1_outros_caracteres_com_abertura_compensando_retorna_true():
    assert correct_bracketing("<a") is True


def test_r1_outros_caracteres_sem_abertura_retorna_false():
    assert correct_bracketing("a<") is False


def test_r1_espacos_sao_tratados_como_fechamento():
    # " " sozinho desce depth para -1 -> False
    assert correct_bracketing(" ") is False


def test_r1_espacos_compensados_por_abertura_retorna_true():
    assert correct_bracketing("< ") is True


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos não string
# ---------------------------------------------------------------------------

# O código itera sobre a entrada; para None levanta TypeError.
def test_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


# Lista de strings é iterável: cada elemento é tratado como um "caractere".
def test_lista_de_strings_iteravel_comportamento_atual():
    assert correct_bracketing(["<", ">"]) is True


def test_lista_de_strings_com_fechamento_extra_retorna_false():
    assert correct_bracketing([">", "<"]) is False


# Inteiro não é iterável -> TypeError.
def test_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(5)


# Caractere unicode qualquer é tratado como não-abertura.
def test_caractere_unicode_tratado_como_fechamento():
    assert correct_bracketing("é") is False
