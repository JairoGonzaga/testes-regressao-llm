import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
#      mantendo a ordem original dos elementos restantes.


def test_r1_exemplo_da_docstring():
    # Verifica o exemplo fornecido na especificação.
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_remove_todas_as_ocorrencias_do_elemento_repetido():
    # Um elemento que ocorre mais de uma vez deve sair por completo.
    assert remove_duplicates([1, 1, 2]) == [2]


def test_r1_remove_elemento_que_aparece_tres_vezes():
    # Ocorrências além de duas também devem ser removidas.
    assert remove_duplicates([5, 5, 5, 7]) == [7]


def test_r1_mantem_elementos_unicos_sem_repeticao():
    # Lista sem duplicatas deve permanecer inalterada.
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_r1_mantem_ordem_original_dos_elementos_restantes():
    # A ordem relativa dos elementos que sobrevivem deve ser preservada.
    assert remove_duplicates([4, 1, 3, 1, 2]) == [4, 3, 2]


def test_r1_remove_repeticoes_em_posicoes_distintas():
    # Duplicatas espalhadas no início, meio e fim devem ser todas removidas.
    assert remove_duplicates([9, 1, 2, 9, 3, 2, 9]) == [1, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: entrada vazia não possui elementos a remover.
    assert remove_duplicates([]) == []


def test_r1_elemento_unico_e_mantido():
    # Fronteira: lista com um único elemento não tem duplicatas.
    assert remove_duplicates([42]) == [42]


def test_r1_todos_elementos_iguais_resultam_em_lista_vazia():
    # Fronteira: todos os elementos ocorrem mais de uma vez, logo todos saem.
    assert remove_duplicates([3, 3, 3, 3]) == []


def test_r1_valores_negativos_e_zero_tratados_como_inteiros_comuns():
    # Inteiros negativos e zero seguem a mesma regra de duplicidade.
    assert remove_duplicates([0, -1, 0, -2, -1, 5]) == [-2, 5]
