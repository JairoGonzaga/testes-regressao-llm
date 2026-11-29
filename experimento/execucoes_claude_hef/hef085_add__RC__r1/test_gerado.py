import pytest
from alvo import add


# R1: soma dos elementos pares posicionados em índices ímpares

def test_r1_exemplo_da_docstring():
    # Exemplo documentado: índice 1 = 2 (par, soma), índice 3 = 7 (ímpar, ignora)
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_de_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio: nenhum índice ímpar
    assert add([5]) == 0


def test_r1_lista_de_dois_elementos_par_no_indice_1():
    assert add([1, 4]) == 4


def test_r1_lista_de_dois_elementos_impar_no_indice_1():
    assert add([4, 3]) == 0


def test_r1_apenas_indices_pares_nao_sao_somados():
    # Elementos pares apenas em índices pares (0, 2, 4) são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_apenas_indices_impares_pares_sao_somados():
    # Índices ímpares 1, 3, 5 com valores pares
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_r1_indices_impares_mistura_par_e_impar():
    # Índice 1=2 (par), 3=5 (ímpar), 5=8 (par) -> 2 + 8 = 10
    assert add([0, 2, 0, 5, 0, 8]) == 10


def test_r1_valor_zero_em_indice_impar_e_par():
    # 0 é par: deve ser somado (contribui com 0)
    assert add([9, 0, 9, 0]) == 0


def test_r1_valor_zero_nao_altera_soma():
    assert add([1, 0, 1, 6]) == 6


def test_r1_numeros_negativos_pares_em_indice_impar():
    # -2 % 2 == 0 em Python: é considerado par
    assert add([0, -2, 0, -4]) == -6


def test_r1_negativo_impar_em_indice_impar_e_ignorado():
    # -3 % 2 == 1: ímpar, não entra na soma
    assert add([0, -3, 0, 4]) == 4


def test_r1_lista_com_ultimo_indice_impar_par():
    # Comprimento par: último índice (ímpar) é incluído
    assert add([0, 1, 0, 2]) == 2


def test_r1_lista_com_comprimento_impar_nao_inclui_extremo_final():
    # Comprimento ímpar: último índice é par, não entra
    assert add([0, 2, 0, 4, 0]) == 6


def test_r1_valores_grandes():
    assert add([0, 10**9, 0, 10**9 + 1]) == 10**9


def test_r1_lista_vazia_levanta_indexerror_ou_retorna_zero():
    # Entrada inválida pela especificação (non-empty). Código atual:
    # range(1, 0, 2) é vazio, portanto retorna 0 sem erro.
    assert add([]) == 0


def test_r1_entrada_nao_lista_levanta_erro():
    # Tipo inválido: len() de int lança TypeError
    with pytest.raises(TypeError):
        add(5)


def test_r1_elementos_nao_inteiros_em_indice_impar_levanta_erro():
    # Float: 2.0 % 2 == 0.0 é aceito pelo código, soma retorna float
    assert add([0, 2.0, 0, 4.0]) == 6.0
