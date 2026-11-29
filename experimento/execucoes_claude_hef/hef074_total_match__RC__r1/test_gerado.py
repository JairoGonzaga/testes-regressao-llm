import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_listas_vazias():
    assert total_match([], []) == []


def test_r1_exemplo_empate_retorna_primeira_lista():
    # 'hi'+'admin' = 7 chars; 'hI'+'Hi' = 4 chars -> lst2 tem menos chars
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_menor_que_lst2():
    # lst1 = 7 chars; lst2 = 2+2+5+7 = 16 chars -> lst1 menor
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_menor_que_lst1():
    # lst1 = 7 chars; lst2 = 2+2+2 = 6 chars -> lst2 menor
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_um_elemento_contra_cinco():
    # lst1 = 1 char; lst2 = 5 chars -> lst1 menor
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R1 - Caminho `if l1 <= l2` (retorna lst1) e `else` (retorna lst2)
# ---------------------------------------------------------------------------

def test_r1_lst1_estritamente_menor_retorna_lst1():
    assert total_match(['a'], ['bb']) == ['a']


def test_r1_lst1_estritamente_maior_retorna_lst2():
    assert total_match(['aa'], ['b']) == ['b']


def test_r1_empate_exato_retorna_lst1():
    # ambos com 2 chars no total
    assert total_match(['ab'], ['cd']) == ['ab']


def test_r1_empate_com_numero_diferente_de_elementos_retorna_lst1():
    # lst1: 1 elemento de 4 chars; lst2: 4 elementos de 1 char
    assert total_match(['abcd'], ['a', 'b', 'c', 'd']) == ['abcd']


# ---------------------------------------------------------------------------
# R1 - Valores-limite: diferença de 1 char de cada lado do empate
# ---------------------------------------------------------------------------

def test_r1_limite_lst1_um_char_a_menos_retorna_lst1():
    # l1 = 2, l2 = 3
    assert total_match(['ab'], ['abc']) == ['ab']


def test_r1_limite_lst1_um_char_a_mais_retorna_lst2():
    # l1 = 3, l2 = 2
    assert total_match(['abc'], ['ab']) == ['ab']


# ---------------------------------------------------------------------------
# Laços e acumulação de comprimentos
# ---------------------------------------------------------------------------

def test_r1_listas_com_um_elemento_vazio_contam_zero():
    # l1 = 0, l2 = 0 -> empate -> lst1
    assert total_match([''], ['']) == ['']


def test_r1_string_vazia_em_lst1_nao_altera_soma():
    # l1 = 0 + 2 = 2 ; l2 = 3 -> lst1
    assert total_match(['', 'ab'], ['abc']) == ['', 'ab']


def test_r1_string_vazia_em_lst2_nao_altera_soma():
    # l1 = 3 ; l2 = 0 + 2 = 2 -> lst2
    assert total_match(['abc'], ['', 'ab']) == ['', 'ab']


def test_r1_soma_considera_todos_os_elementos_da_lista():
    # l1 = 1+1+1 = 3 ; l2 = 2 -> lst2
    assert total_match(['a', 'b', 'c'], ['xy']) == ['xy']


def test_r1_lista_vazia_contra_lista_nao_vazia_retorna_vazia():
    # l1 = 0 ; l2 = 2 -> lst1 (vazia)
    assert total_match([], ['ab']) == []


def test_r1_lista_nao_vazia_contra_lista_vazia_retorna_vazia():
    # l1 = 2 ; l2 = 0 -> lst2 (vazia)
    assert total_match(['ab'], []) == []


# ---------------------------------------------------------------------------
# R1 - Sensibilidade a maiúsculas/minúsculas e identidade do retorno
# ---------------------------------------------------------------------------

def test_r1_contagem_considera_caracteres_nao_alfabeticos():
    # '12' = 2 chars; 'abc' = 3 chars -> lst1
    assert total_match(['12'], ['abc']) == ['12']


def test_r1_maiusculas_e_minusculas_contam_igual():
    # 'AB' = 2 ; 'cd' = 2 -> empate -> lst1
    assert total_match(['AB'], ['cd']) == ['AB']


def test_r1_retorno_e_a_mesma_lista_objeto_quando_lst1_escolhida():
    lst1 = ['a']
    lst2 = ['bb']
    assert total_match(lst1, lst2) is lst1


def test_r1_retorno_e_a_mesma_lista_objeto_quando_lst2_escolhida():
    lst1 = ['aa']
    lst2 = ['b']
    assert total_match(lst1, lst2) is lst2


def test_r1_nao_modifica_as_listas_de_entrada():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'hi', 'hi']
    copia1 = list(lst1)
    copia2 = list(lst2)
    total_match(lst1, lst2)
    assert lst1 == copia1
    assert lst2 == copia2


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: propagação de exceção)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_em_lst1_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r1_entrada_none_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r1_elemento_nao_string_em_lst1_levanta_type_error():
    # len(int) não é suportado
    with pytest.raises(TypeError):
        total_match([1], ['a'])


def test_r1_elemento_nao_string_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], [None])


def test_r1_argumentos_faltando_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'])
