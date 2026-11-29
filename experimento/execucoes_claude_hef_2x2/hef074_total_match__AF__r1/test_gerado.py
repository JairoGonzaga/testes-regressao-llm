import pytest
from alvo import total_match


# R1 — Retorna a lista cujo total de caracteres é menor que o da outra lista.
# Em caso de empate, retorna a primeira lista (lst1).

def test_r1_listas_vazias_retorna_lista_vazia():
    # Exemplo da docstring: total_match([], []) ➞ []
    assert total_match([], []) == []


def test_r1_empate_retorna_primeira_lista():
    # Exemplo da docstring: 'hI'+'Hi' = 4 chars, 'hi'+'admin' = 7 chars.
    # Aqui ambos somam 4 caracteres: ['hI', 'Hi'] (4) vs ['hi', 'hi'] (4) -> retorna a primeira.
    lst1 = ['hI', 'Hi']
    lst2 = ['hi', 'hi']
    assert total_match(lst1, lst2) == ['hI', 'Hi']


def test_r1_lst2_com_menos_caracteres_retorna_lst2():
    # Exemplo da docstring: ['hi','admin'] (7) vs ['hI','Hi'] (4) -> ['hI','Hi']
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_lst1_com_menos_caracteres_retorna_lst1():
    # Exemplo da docstring: ['hi','admin'] (7) vs ['hi','hi','admin','project'] (18)
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_lst2_com_menos_caracteres_mesmo_com_mais_strings():
    # Exemplo da docstring: ['hi','admin'] (7) vs ['hI','hi','hi'] (6) -> ['hI','hi','hi']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_listas_com_um_elemento_cada_retorna_lst2_quando_menor():
    # Exemplo da docstring: ['4'] (1) vs ['1','2','3','4','5'] (5) -> ['4']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# R1 — Fronteira: uma lista vazia contra uma não vazia
def test_r1_lst1_vazia_e_lst2_nao_vazia_retorna_lst1():
    # 0 caracteres < n caracteres -> retorna lst1 (menor total)
    assert total_match([], ['a']) == []


def test_r1_lst2_vazia_e_lst1_nao_vazia_retorna_lst2():
    # n caracteres > 0 caracteres -> retorna lst2 (menor total)
    assert total_match(['a'], []) == []


# R1 — Fronteira: strings vazias contam como zero caracteres
def test_r1_strings_vazias_contam_zero_caracteres():
    # lst1 total 0, lst2 total 3 -> retorna lst1
    assert total_match(['', ''], ['abc']) == ['', '']


def test_r1_empate_com_strings_vazias_retorna_primeira_lista():
    # Ambas com total 0 -> empate -> retorna lst1
    assert total_match([''], ['', '']) == ['']


# R1 — Fronteira: diferença mínima de um caractere
def test_r1_diferenca_de_um_caractere_retorna_lista_menor():
    # lst1 total 3, lst2 total 4 -> retorna lst1
    assert total_match(['abc'], ['abcd']) == ['abc']


def test_r1_diferenca_de_um_caractere_invertida_retorna_lista_menor():
    # lst1 total 4, lst2 total 3 -> retorna lst2
    assert total_match(['abcd'], ['abc']) == ['abc']


# R1 — Contagem considera o total somado de todas as strings da lista
def test_r1_soma_total_de_caracteres_nao_numero_de_strings():
    # lst1 tem 1 string com 5 chars; lst2 tem 3 strings com 1 char cada (total 3)
    # Se contasse strings, lst1 (1) seria menor; pela regra, lst2 (3) < lst1 (5)
    assert total_match(['abcde'], ['a', 'b', 'c']) == ['a', 'b', 'c']


# R1 — Diferenciação de maiúsculas/minúsculas não altera a contagem de caracteres
def test_r1_caixa_nao_altera_contagem_de_caracteres():
    # 'HELLO' e 'hello' têm o mesmo número de caracteres -> empate -> lst1
    assert total_match(['HELLO'], ['hello']) == ['HELLO']
