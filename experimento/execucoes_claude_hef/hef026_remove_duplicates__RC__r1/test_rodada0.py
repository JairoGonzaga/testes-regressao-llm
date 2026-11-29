import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
# preservando a ordem original da entrada.


def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring: 2 aparece duas vezes e é removido.
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert remove_duplicates([]) == []


def test_r1_elemento_unico_e_mantido():
    assert remove_duplicates([7]) == [7]


def test_r1_sem_duplicatas_retorna_todos_na_mesma_ordem():
    assert remove_duplicates([5, 1, 4, 2, 3]) == [5, 1, 4, 2, 3]


def test_r1_todos_iguais_retorna_lista_vazia():
    assert remove_duplicates([9, 9, 9, 9]) == []


def test_r1_par_de_iguais_e_removido_por_completo():
    assert remove_duplicates([4, 4]) == []


def test_r1_remove_todas_as_ocorrencias_do_elemento_repetido():
    # Três ocorrências de 2 devem sair todas, não só as extras.
    assert remove_duplicates([2, 1, 2, 3, 2]) == [1, 3]


def test_r1_preserva_ordem_relativa_dos_unicos():
    assert remove_duplicates([3, 1, 2, 1, 4, 3, 5]) == [2, 4, 5]


def test_r1_duplicata_no_inicio_e_no_fim():
    assert remove_duplicates([1, 2, 3, 1]) == [2, 3]


def test_r1_duplicatas_consecutivas():
    assert remove_duplicates([1, 1, 2, 3, 3]) == [2]


def test_r1_multiplos_grupos_de_duplicatas():
    assert remove_duplicates([1, 2, 1, 2, 3, 4, 4]) == [3]


def test_r1_inteiros_negativos_e_zero():
    assert remove_duplicates([0, -1, 0, -2, -1, 5]) == [-2, 5]


def test_r1_negativo_e_positivo_iguais_em_modulo_sao_distintos():
    # -3 e 3 são valores diferentes; nenhum deve ser removido por isso.
    assert remove_duplicates([-3, 3]) == [-3, 3]


def test_r1_valores_grandes():
    big = 10**18
    assert remove_duplicates([big, 1, big, 2]) == [1, 2]


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = [1, 2, 3, 2, 4]
    copia = list(entrada)
    remove_duplicates(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado is not entrada


def test_r1_limite_dois_ocorrencias_removido_tres_removido():
    # Fronteira do predicado c[n] <= 1: contagem 1 mantém, 2 remove.
    assert remove_duplicates([8, 8]) == []
    assert remove_duplicates([8]) == [8]


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([], []),
        ([1], [1]),
        ([1, 1], []),
        ([1, 2], [1, 2]),
        ([1, 2, 1], [2]),
        ([1, 2, 3, 2, 4], [1, 3, 4]),
    ],
)
def test_r1_tabela_de_casos(entrada, esperado):
    assert remove_duplicates(entrada) == esperado


# Entradas inválidas: a regra não define tratamento de erro e o código
# não valida tipos. Fixamos o comportamento atual observado.


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_r1_elementos_nao_hashaveis_levantam_type_error():
    # Counter exige elementos hasheáveis.
    with pytest.raises(TypeError):
        remove_duplicates([[1], [1]])
