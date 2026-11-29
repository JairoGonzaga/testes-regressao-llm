import pytest
from alvo import sort_numbers


# ---------------------------------------------------------------------------
# R1 — Ordenação de números por extenso, do menor para o maior
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_todos_os_digitos_em_ordem_reversa():
    entrada = 'nine eight seven six five four three two one zero'
    esperado = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == esperado


def test_r1_todos_os_digitos_ja_ordenados():
    entrada = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == entrada


def test_r1_valor_minimo_zero_isolado():
    assert sort_numbers('zero') == 'zero'


def test_r1_valor_maximo_nine_isolado():
    assert sort_numbers('nine') == 'nine'


def test_r1_menor_e_maior_valor_invertidos():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_menor_valor_zero_no_meio():
    assert sort_numbers('five zero nine') == 'zero five nine'


def test_r1_palavras_repetidas_sao_mantidas():
    assert sort_numbers('two one two one') == 'one one two two'


def test_r1_todas_iguais():
    assert sort_numbers('four four four') == 'four four four'


def test_r1_par_adjacente_fora_de_ordem():
    assert sort_numbers('two one') == 'one two'


def test_r1_par_adjacente_ja_ordenado():
    assert sort_numbers('one two') == 'one two'


def test_r1_eight_nine_fora_de_ordem():
    assert sort_numbers('nine eight') == 'eight nine'


def test_r1_seis_e_sete_fora_de_ordem():
    assert sort_numbers('seven six') == 'six seven'


# ---------------------------------------------------------------------------
# R1 — Caminho do split/filtro de vazios (`if x`): espaços extras são ignorados
# ---------------------------------------------------------------------------

def test_r1_espacos_duplos_entre_palavras_sao_ignorados():
    assert sort_numbers('three  one  five') == 'one three five'


def test_r1_espaco_no_inicio_e_ignorado():
    assert sort_numbers(' three one') == 'one three'


def test_r1_espaco_no_fim_e_ignorado():
    assert sort_numbers('three one ') == 'one three'


def test_r1_espacos_no_inicio_e_fim_e_ignorados():
    assert sort_numbers('  three one five  ') == 'one three five'


def test_r1_apenas_espacos_retorna_string_vazia():
    assert sort_numbers('   ') == ''


def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_um_unico_espaco_retorna_string_vazia():
    assert sort_numbers(' ') == ''


def test_r1_muitos_espacos_consecutivos_retornam_string_vazia():
    assert sort_numbers('     ') == ''


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (palavras fora do conjunto): o código levanta KeyError
# ---------------------------------------------------------------------------

def test_r1_palavra_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_numero_em_algarismos_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('3 1 5')


def test_r1_palavra_em_maiusculas_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three One')


def test_r1_palavra_invalida_unica_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('ten')


def test_r1_palavra_valida_com_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('one twelve')


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import sort_numbers


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import sort_numbers
