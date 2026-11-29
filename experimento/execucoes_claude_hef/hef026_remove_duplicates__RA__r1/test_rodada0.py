import pytest
from alvo import remove_duplicates


# R1 — Remove todos os elementos que ocorrem mais de uma vez,
# preservando a ordem original da entrada.


def test_r1_exemplo_da_docstring():
    # Caso do exemplo oficial: 2 aparece duas vezes e deve ser removido
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert remove_duplicates([]) == []


def test_r1_elemento_unico_e_mantido():
    assert remove_duplicates([7]) == [7]


def test_r1_sem_duplicatas_retorna_todos_os_elementos_na_mesma_ordem():
    assert remove_duplicates([5, 1, 4, 2, 3]) == [5, 1, 4, 2, 3]


def test_r1_todos_iguais_retorna_lista_vazia():
    # Todo elemento ocorre mais de uma vez, logo todos são removidos
    assert remove_duplicates([9, 9, 9, 9]) == []


def test_r1_par_de_iguais_e_removido_por_completo():
    assert remove_duplicates([4, 4]) == []


def test_r1_duplicata_com_tres_ocorrencias_e_removida():
    assert remove_duplicates([1, 2, 1, 3, 1]) == [2, 3]


def test_r1_limite_contagem_dois_remove_e_contagem_um_mantem():
    # Fronteira do comparador c[n] <= 1: contagem 1 mantém, contagem 2 remove
    assert remove_duplicates([1, 2, 2]) == [1]


def test_r1_limite_contagem_um_no_inicio_e_no_fim():
    assert remove_duplicates([8, 3, 3, 5]) == [8, 5]
    assert remove_duplicates([3, 3, 5, 8]) == [5, 8]


def test_r1_preserva_ordem_relativa_dos_unicos():
    assert remove_duplicates([10, 20, 10, 30, 40, 20, 50]) == [30, 40, 50]


def test_r1_duplicatas_nao_consecutivas_sao_removidas():
    assert remove_duplicates([1, 5, 2, 5, 3, 1]) == [2, 3]


def test_r1_valores_negativos_e_zero_tratados_como_inteiros_comuns():
    assert remove_duplicates([-1, 0, -1, 0, 2]) == [2]
    assert remove_duplicates([0, -3, 0, 4]) == [-3, 4]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2, 4]
    copia = list(entrada)
    remove_duplicates(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_a_mesma_referencia():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado is not entrada


def test_r1_grande_volume_com_padrao_repetido():
    entrada = list(range(1000)) + list(range(500))
    # 0..499 aparecem duas vezes (removidos); 500..999 aparecem uma vez (mantidos)
    assert remove_duplicates(entrada) == list(range(500, 1000))


def test_r1_entrada_invalida_nao_iteravel_levanta_erro():
    # Entrada None não é iterável; o Counter/comprehension levanta TypeError
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_r1_entrada_com_nao_inteiro_ainda_e_processada_por_igualdade():
    # O código não valida tipos: strings são tratadas por igualdade/hash
    assert remove_duplicates(["a", "b", "a"]) == ["b"]
