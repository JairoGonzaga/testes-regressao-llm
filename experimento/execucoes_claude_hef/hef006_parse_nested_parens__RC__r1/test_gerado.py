"""Testes de regressão para parse_nested_parens.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para essas entradas fará o teste falhar.
"""
import pytest

from alvo import parse_nested_parens


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring e profundidade máxima por grupo
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_r1_grupo_unico_profundidade_dois():
    assert parse_nested_parens('(()())') == [2]


def test_r1_grupo_unico_profundidade_tres():
    assert parse_nested_parens('((()))') == [3]


def test_r1_grupo_unico_profundidade_um():
    assert parse_nested_parens('()') == [1]


def test_r1_profundidade_e_maximo_nao_soma():
    # Dois pares sequenciais em profundidade 2 -> máximo é 2, não 4
    assert parse_nested_parens('(()) (())') == [2, 2]


def test_r1_profundidade_depois_de_fechar_grupos_profundos():
    # Pico em 3 no início; resto mais raso não altera o máximo
    assert parse_nested_parens('((())()())') == [3]


def test_r1_pico_no_meio_do_grupo():
    assert parse_nested_parens('()(())()') == [2]


def test_r1_pico_no_final_do_grupo():
    assert parse_nested_parens('()()(((())))') == [4]


# ---------------------------------------------------------------------------
# R1 — Caminho do `if c == '('` (abre parêntese) vs. `else` (fecha)
# ---------------------------------------------------------------------------

def test_r1_so_abertura_conta_profundidade():
    # Apenas '(' : depth sobe até o tamanho da string
    assert parse_nested_parens('((((') == [4]


def test_r1_caractere_nao_parentese_vai_para_else_e_decrementa():
    # Qualquer caractere diferente de '(' é tratado como fechamento
    # ')' gera decremento; 'x' também cai no else e decrementa.
    assert parse_nested_parens('(x') == [1]


def test_r1_fechamento_sem_abertura_gera_profundidade_negativa_sem_efeito():
    # depth desce abaixo de zero, max_depth permanece 0
    assert parse_nested_parens(')))') == [0]


def test_r1_fechamentos_extras_nao_reduzem_maximo_ja_atingido():
    assert parse_nested_parens('(()))))') == [2]




# ---------------------------------------------------------------------------
# R1 — Caminho de `max(depth, max_depth)`: atualiza só quando depth cresce
# ---------------------------------------------------------------------------

def test_r1_max_depth_nao_diminui_ao_fechar():
    assert parse_nested_parens('((()))()') == [3]


def test_r1_max_depth_igual_a_depth_nao_altera():
    # Após atingir 2, voltar a 1 e subir de novo a 2 mantém 2
    assert parse_nested_parens('(()()())') == [2]


# ---------------------------------------------------------------------------
# R1 — Separação por espaço e filtragem de strings vazias (`if x`)
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_lista_vazia():
    assert parse_nested_parens('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_nested_parens('   ') == []


def test_r1_espacos_multiplos_entre_grupos_sao_ignorados():
    assert parse_nested_parens('(())    ()') == [2, 1]


def test_r1_espaco_no_inicio_e_no_fim_sao_ignorados():
    assert parse_nested_parens('  (()) ()  ') == [2, 1]


def test_r1_um_unico_grupo_sem_espacos_extras():
    assert parse_nested_parens('(())') == [2]


def test_r1_grupo_vazio_entre_espacos_produz_zero():
    # Token '' é filtrado pelo `if x`, mas um grupo composto só de
    # caracteres de fechamento gera 0
    assert parse_nested_parens('() ))') == [1, 0]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_caractere_unico_abertura():
    assert parse_nested_parens('(') == [1]


def test_r1_caractere_unico_fechamento():
    assert parse_nested_parens(')') == [0]


def test_r1_caractere_unico_outro():
    assert parse_nested_parens('a') == [0]


def test_r1_profundidade_grande():
    n = 50
    assert parse_nested_parens('(' * n + ')' * n) == [n]


def test_r1_muitos_grupos_simples():
    entrada = ' '.join(['()'] * 20)
    assert parse_nested_parens(entrada) == [1] * 20


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_attribute_error():
    # paren_string.split não existe em None
    with pytest.raises(AttributeError):
        parse_nested_parens(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        parse_nested_parens(123)


def test_r1_lista_levanta_attribute_error():
    # list não possui .split
    with pytest.raises(AttributeError):
        parse_nested_parens(['(())'])




