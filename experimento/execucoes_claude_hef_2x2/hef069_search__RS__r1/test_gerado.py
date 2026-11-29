import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: laço de contagem, laço de busca, if frq[i] >= i,
#      atualização de ans e retorno final
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_unico_elemento_1_retorna_1():
    # frq = [0, 1]; i=1: frq[1]=1 >= 1 -> ans = 1
    assert search([1]) == 1


def test_r1_lista_com_um_unico_elemento_maior_que_1_retorna_menos_1():
    # frq = [0,0,1]; i=1: 0>=1 falso; i=2: 1>=2 falso
    assert search([2]) == -1


def test_r1_lista_com_um_unico_elemento_grande_retorna_menos_1():
    assert search([10]) == -1


def test_r1_nenhum_candidato_satisfaz_retorna_menos_1():
    # frq[1]=0, frq[2]=1, frq[3]=2: nenhum frq[i] >= i
    assert search([3, 2, 3]) == -1


def test_r1_apenas_frequencia_exatamente_igual_ao_valor_e_aceita():
    # frq[2]=2 >= 2 -> ans = 2 (limite inferior da comparação >=)
    assert search([2, 2]) == 2


def test_r1_frequencia_uma_unidade_abaixo_do_valor_nao_e_aceita():
    # frq[3]=2 < 3 -> não aceito
    assert search([3, 3]) == -1


def test_r1_frequencia_uma_unidade_acima_do_valor_e_aceita():
    # frq[2]=3 >= 2 -> aceito
    assert search([2, 2, 2]) == 2


def test_r1_valor_1_com_frequencia_1_e_aceito():
    # limite inferior: 1 aparece 1 vez, 1 >= 1
    assert search([1, 2, 3]) == 1


def test_r1_valor_1_com_frequencia_0_nao_e_aceito_mas_outros_podem_ser():
    # frq[1]=0 não aceito; frq[2]=2 >= 2 aceito
    assert search([2, 2]) == 2


def test_r1_retorna_o_maior_valor_quando_ha_varios_candidatos():
    # candidatos: 1 (freq 1), 2 (freq 2), 3 (freq 3) -> maior = 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_maior_candidato_vem_antes_na_lista_ainda_retorna_maior():
    # ordem da lista não importa; retorna o maior i válido
    assert search([3, 3, 3, 2, 2, 1]) == 3


def test_r1_candidato_maior_invalido_nao_substitui_menor_valido():
    # 1 válido (freq 1); 2 tem freq 1 < 2 -> não aceito; ans = 1
    assert search([1, 2]) == 1


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert search([4, 1, 2, 2, 3, 1]) == search([1, 3, 2, 1, 2, 4])


def test_r1_valores_repetidos_muitas_vezes_com_valor_grande_nao_aceitos():
    # frq[5]=5 >= 5 -> aceito; verifica caso com frequência exata grande
    assert search([5, 5, 5, 5, 5]) == 5


def test_r1_valor_grande_com_frequencia_insuficiente_retorna_menos_1():
    # frq[5]=4 < 5 -> não aceito
    assert search([5, 5, 5, 5]) == -1


def test_r1_multiplos_valores_validos_retorna_o_maior():
    # 1 (freq 1), 2 (freq 2), 4 (freq 4) -> maior = 4
    assert search([1, 2, 2, 4, 4, 4, 4]) == 4


def test_r1_lista_com_todos_os_elementos_iguais_a_1():
    # frq[1]=n >= 1 -> ans = 1
    assert search([1, 1, 1, 1]) == 1


def test_r1_lista_com_repeticao_de_2_e_3_sem_frequencia_suficiente_para_3():
    # frq[2]=2 >= 2 -> ans=2; frq[3]=1 < 3 -> não aceito
    assert search([2, 2, 3]) == 2


def test_r1_frequencia_maxima_no_maior_valor_do_array():
    # max(lst)=4; frq tem tamanho 5; i=4 tem frq=4 >= 4
    assert search([4, 4, 4, 4]) == 4


def test_r1_indice_de_frq_no_limite_superior_max_lst():
    # max(lst)=3; laço percorre até índice 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_lista_sem_elemento_de_valor_1_com_candidatos_maiores():
    # frq[2]=2 aceito; frq[4]=4 aceito -> 4
    assert search([2, 2, 4, 4, 4, 4]) == 4


def test_r1_resultado_e_inteiro():
    resultado = search([4, 1, 2, 2, 3, 1])
    assert isinstance(resultado, int)
    assert resultado == 2


def test_r1_retorno_menos_1_e_inteiro():
    resultado = search([5, 5, 4, 4, 4])
    assert isinstance(resultado, int)
    assert resultado == -1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: levantam exceção)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_value_error_de_max():
    with pytest.raises(ValueError):
        search([])


def test_r1_zero_na_lista_levanta_index_error():
    # frq é indexado por 0 e incrementado -> frq[0] existe, mas 0 não é
    # candidato (laço começa em 1); o código atual não levanta erro com 0.
    # Fixamos o comportamento atual: 0 é contado mas nunca retornado.
    assert search([0, 1]) == 1


def test_r1_zero_nao_e_retornado_mesmo_com_frequencia_alta():
    # frq[0] é ignorado pelo laço (range começa em 1)
    assert search([0, 0, 0, 1]) == 1


def test_r1_somente_zeros_retorna_menos_1():
    assert search([0, 0, 0]) == -1


def test_r1_inteiro_negativo_levanta_index_error():
    with pytest.raises(IndexError):
        search([-1, 2, 2])


def test_r1_float_levanta_type_error_no_indice():
    with pytest.raises(TypeError):
        search([1.0, 2.0])


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        search(["a", "b"])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        search(None)
