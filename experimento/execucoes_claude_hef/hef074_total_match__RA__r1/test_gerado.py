import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_exemplo_listas_vazias():
    assert total_match([], []) == []


def test_r1_exemplo_mesmo_total_retorna_primeira():
    # 'hi' + 'admin' = 7 chars; 'hI' + 'Hi' = 4 chars -> lst2 tem menos chars
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_menor_total():
    # lst1 = 7 chars; lst2 = 2+2+5+7 = 16 chars
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_menor_total():
    # lst1 = 7 chars; lst2 = 2+2+2 = 6 chars
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_lst1_unico_elemento_menor():
    # lst1 = 1 char; lst2 = 5 chars
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R1 — Caminho if (l1 <= l2): retorna lst1
# ---------------------------------------------------------------------------

def test_r1_ambas_vazias_retorna_lst1_identidade():
    lst1 = []
    lst2 = []
    assert total_match(lst1, lst2) is lst1


def test_r1_lst1_vazia_lst2_nao_vazia_retorna_lst1():
    # l1 = 0 <= l2 = 3
    assert total_match([], ['abc']) == []


def test_r1_lst1_nao_vazia_lst2_vazia_retorna_lst2():
    # l1 = 3 > l2 = 0 -> retorna lst2 (vazia)
    assert total_match(['abc'], []) == []


def test_r1_lst1_vazia_lst2_vazia_string_retorna_lst1():
    # l1 = 0 <= l2 = 0 (strings vazias contam 0 chars) -> retorna lst1
    lst1 = []
    lst2 = ['']
    assert total_match(lst1, lst2) is lst1


def test_r1_strings_vazias_em_ambas_retorna_lst1():
    lst1 = ['', '']
    lst2 = ['']
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Caminho else (l1 > l2): retorna lst2
# ---------------------------------------------------------------------------

def test_r1_lst1_um_char_maior_que_lst2_retorna_lst2():
    # l1 = 2 > l2 = 1
    assert total_match(['ab'], ['a']) == ['a']


def test_r1_lst1_mais_chars_retorna_lst2_identidade():
    lst1 = ['abcdef']
    lst2 = ['ab']
    assert total_match(lst1, lst2) is lst2


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação l1 <= l2
# ---------------------------------------------------------------------------

def test_r1_limite_l1_igual_l2_retorna_lst1():
    # l1 = 4, l2 = 4 -> igualdade cai no ramo if (<=)
    lst1 = ['ab', 'cd']
    lst2 = ['abcd']
    assert total_match(lst1, lst2) is lst1


def test_r1_limite_l1_uma_unidade_menor_retorna_lst1():
    # l1 = 3, l2 = 4
    lst1 = ['abc']
    lst2 = ['abcd']
    assert total_match(lst1, lst2) is lst1


def test_r1_limite_l1_uma_unidade_maior_retorna_lst2():
    # l1 = 5, l2 = 4
    lst1 = ['abcde']
    lst2 = ['abcd']
    assert total_match(lst1, lst2) is lst2


def test_r1_limite_igualdade_com_listas_de_tamanhos_diferentes_retorna_lst1():
    # l1 = 6 (1 elemento), l2 = 6 (3 elementos) -> igualdade, retorna lst1
    lst1 = ['abcdef']
    lst2 = ['ab', 'cd', 'ef']
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Laços: somatório de múltiplos elementos
# ---------------------------------------------------------------------------

def test_r1_laco_soma_todos_elementos_lst1():
    # l1 = 1+2+3 = 6; l2 = 5 -> l1 > l2 -> retorna lst2
    lst1 = ['a', 'bb', 'ccc']
    lst2 = ['abcde']
    assert total_match(lst1, lst2) is lst2


def test_r1_laco_soma_todos_elementos_lst2():
    # l1 = 5; l2 = 1+2+3 = 6 -> l1 <= l2 -> retorna lst1
    lst1 = ['abcde']
    lst2 = ['a', 'bb', 'ccc']
    assert total_match(lst1, lst2) is lst1


def test_r1_laco_um_unico_elemento_cada_lado():
    assert total_match(['a'], ['bb']) == ['a']


def test_r1_laco_muitos_elementos_pequenos_vs_um_grande():
    lst1 = ['a'] * 10          # 10 chars
    lst2 = ['abcdefghijk']     # 11 chars
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Retorno preserva identidade do objeto (não é cópia)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_mesmo_objeto_lst1():
    lst1 = ['a']
    lst2 = ['bb']
    assert total_match(lst1, lst2) is lst1


def test_r1_retorno_e_mesmo_objeto_lst2():
    lst1 = ['aaa']
    lst2 = ['b']
    assert total_match(lst1, lst2) is lst2


def test_r1_nao_modifica_listas_de_entrada():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'hi', 'hi']
    copia1 = list(lst1)
    copia2 = list(lst2)
    total_match(lst1, lst2)
    assert lst1 == copia1
    assert lst2 == copia2


# ---------------------------------------------------------------------------
# R1 — Contagem de caracteres (não de elementos)
# ---------------------------------------------------------------------------

def test_r1_conta_caracteres_nao_elementos():
    # lst1 tem 2 elementos mas 2 chars; lst2 tem 1 elemento com 3 chars
    lst1 = ['a', 'b']
    lst2 = ['abc']
    assert total_match(lst1, lst2) is lst1


def test_r1_conta_caracteres_com_espacos():
    # ' ' conta como 1 char
    lst1 = ['   ']     # 3
    lst2 = ['ab']      # 2
    assert total_match(lst1, lst2) == ['ab']


def test_r1_caracteres_unicode_contam_como_um_cada():
    lst1 = ['ção']     # 3 caracteres Unicode
    lst2 = ['ab']      # 2
    assert total_match(lst1, lst2) == ['ab']


def test_r1_diferenca_maiusculas_nao_altera_contagem():
    lst1 = ['ABC']
    lst2 = ['abc']
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_lst1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r1_entrada_lst2_none_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r1_elemento_nao_string_levanta_typeerror():
    # len(5) não é suportado
    with pytest.raises(TypeError):
        total_match([5], ['a'])


def test_r1_elemento_none_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match([None], ['a'])


def test_r1_lst1_string_em_vez_de_lista_itera_caracteres():
    # Comportamento atual: string é iterável; cada caractere é um "st" de len 1
    # 'ab' -> l1 = 2; ['abc'] -> l2 = 3 -> retorna lst1 ('ab')
    assert total_match('ab', ['abc']) == 'ab'


def test_r1_lst2_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], 5)
