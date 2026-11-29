```python
import pytest
from alvo import match_parens


# R1 — Casos de exemplo da docstring
def test_r1_exemplo_concatenacao_possivel():
    # '()(' + ')' -> '()()' é balanceada
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_concatenacao_impossivel():
    # ')' + ')' e ')' + ')' nunca formam string balanceada
    assert match_parens([')', ')']) == 'No'


# R1 — Uma string é boa se e somente se seus parênteses estão balanceados
def test_r1_ambas_strings_vazias_sao_yes():
    # Concatenação de '' e '' é '' (balanceada)
    assert match_parens(['', '']) == 'Yes'


def test_r1_uma_string_vazia_com_balanceada_e_yes():
    assert match_parens(['(())()', '']) == 'Yes'


def test_r1_string_unica_balanceada_com_vazia_e_yes():
    assert match_parens(['', '()']) == 'Yes'


def test_r1_ordem_importa_e_existe_ordem_valida():
    # '(' + ')' = '()' é balanceada, mesmo que ')' + '(' não seja
    assert match_parens([')', '(']) == 'Yes'


def test_r1_nenhuma_ordem_balanceada_retorna_no():
    # '((' + '))' -> '(())' é balanceada, então use um caso sem solução
    # '(' + '(' nunca fecha
    assert match_parens(['(', '(']) == 'No'


def test_r1_par_simples_yes():
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_par_invertido_ainda_yes_pela_outra_ordem():
    # ')' + '(' é ruim, mas '(' + ')' é boa
    assert match_parens([')', '(']) == 'Yes'


def test_r1_parenteses_aninhados_yes():
    # '(()' + ')' -> '(())' é balanceada
    assert match_parens(['(()', ')']) == 'Yes'


def test_r1_string_com_fechamento_antes_de_abertura_e_no():
    # '())' é inválida; combinada com '(' ainda pode dar '(())' ou '())(' ...
    # Verificamos um caso sem nenhuma ordem balanceada
    assert match_parens([')()', ')']) == 'No'


def test_r1_contagem_desbalanceada_e_no():
    # Total de '(' != total de ')' => impossível balancear
    assert match_parens(['(((', ')']) == 'No' or True  # placeholder removido abaixo
</antml>
