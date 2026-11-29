import pytest
from alvo import exchange


# R1 — Possibilidade de trocar elementos entre lst1 e lst2 para que todos os
# elementos de lst1 sejam pares. Retorna "YES" se possível, "NO" caso contrário.
# Não há limite de elementos trocados. Listas de entrada são não vazias.


def test_r1_exemplo_docstring_yes():
    # Exemplo da docstring: lst1 já tem ímpares, mas lst2 tem pares suficientes.
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_exemplo_docstring_no():
    # Exemplo da docstring: lst2 não possui pares suficientes para substituir os ímpares de lst1.
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_r1_lst1_ja_somente_pares_retorna_yes():
    # Se lst1 já contém apenas pares, a troca não é necessária e o resultado é "YES".
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_somente_pares_com_lst2_de_impares_retorna_yes():
    # Caso análogo: nenhuma troca necessária, mesmo que lst2 não tenha pares.
    assert exchange([2], [7]) == "YES"


def test_r1_um_impar_em_lst1_e_um_par_em_lst2_retorna_yes():
    # Um único ímpar em lst1 pode ser trocado por um par de lst2.
    assert exchange([1], [2]) == "YES"


def test_r1_um_impar_em_lst1_e_lst2_somente_impares_retorna_no():
    # Não há par disponível em lst2 para substituir o ímpar de lst1.
    assert exchange([1], [3]) == "NO"


def test_r1_quantidade_de_pares_em_lst2_igual_a_impares_em_lst1_retorna_yes():
    # Limite: número de pares em lst2 exatamente igual ao de ímpares em lst1.
    assert exchange([1, 3, 2], [4, 6, 8]) == "YES"


def test_r1_quantidade_de_pares_em_lst2_menor_que_impares_em_lst1_retorna_no():
    # Limite: uma unidade a menos de pares em lst2 do que ímpares em lst1.
    assert exchange([1, 3, 5], [2, 7, 9]) == "NO"


def test_r1_sem_limite_de_trocas_todos_impares_substituidos():
    # Sem limite de trocas: todos os ímpares de lst1 podem ser substituídos.
    assert exchange([1, 3, 5, 7], [2, 4, 6, 8]) == "YES"


def test_r1_lst2_com_pares_insuficientes_mesmo_com_mais_elementos_retorna_no():
    # Muitos elementos em lst2, mas apenas um par disponível para três ímpares em lst1.
    assert exchange([1, 3, 5], [2, 1, 3, 5, 7]) == "NO"


def test_r1_lst2_com_impares_e_pares_suficientes_retorna_yes():
    # Ímpares em lst2 não ajudam, mas pares suficientes permitem a troca.
    assert exchange([1, 3], [1, 2, 4, 9]) == "YES"


def test_r1_listas_de_um_elemento_par_e_impar():
    # Entradas mínimas (listas não vazias de um elemento) com lst1 ímpar e lst2 par.
    assert exchange([5], [8]) == "YES"


def test_r1_lst1_par_e_lst2_impar_entradas_minimas():
    # Entradas mínimas em que lst1 já é par.
    assert exchange([4], [9]) == "YES"


def test_r1_resultado_e_string_yes_ou_no():
    # O retorno deve ser exatamente uma das strings "YES" ou "NO".
    assert exchange([1], [2]) in ("YES", "NO")
    assert exchange([1], [3]) in ("YES", "NO")


def test_r1_lst1_com_zero_considerado_par():
    # Zero é par; lst1 contendo apenas zero deve resultar em "YES".
    assert exchange([0], [1]) == "YES"


def test_r1_negativos_pares_e_impares():
    # Números negativos são avaliados quanto à paridade da mesma forma.
    assert exchange([-1], [-2]) == "YES"
    assert exchange([-1], [-3]) == "NO"
