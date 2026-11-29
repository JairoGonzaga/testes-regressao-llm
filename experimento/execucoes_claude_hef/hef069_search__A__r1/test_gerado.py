import pytest
from alvo import search


# R1 — Retorna o maior inteiro positivo cuja frequência é >= ao próprio valor.
# Se nenhum existir, retorna -1.

def test_r1_exemplo_1_retorna_2():
    # [4,1,2,2,3,1]: freq(1)=2>=1, freq(2)=2>=2, freq(3)=1<3, freq(4)=1<4 -> maior válido = 2
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_2_retorna_3():
    # [1,2,2,3,3,3,4,4,4]: freq(3)=3>=3, freq(4)=3<4 -> maior válido = 3
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_3_retorna_menos_1():
    # [5,5,4,4,4]: freq(4)=3<4, freq(5)=2<5 -> nenhum válido
    assert search([5, 5, 4, 4, 4]) == -1


def test_r1_nenhum_valor_valido_retorna_menos_1():
    # Todos os valores aparecem menos vezes que o próprio valor
    assert search([2, 3, 3]) == -1


def test_r1_elemento_unico_1_retorna_1():
    # freq(1)=1>=1 -> retorna 1
    assert search([1]) == 1


def test_r1_elemento_unico_maior_que_1_retorna_menos_1():
    # freq(2)=1<2 -> nenhum válido
    assert search([2]) == -1


def test_r1_varios_valores_validos_retorna_o_maior():
    # freq(1)=1>=1, freq(2)=2>=2, freq(3)=3>=3 -> maior válido = 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_valor_limite_frequencia_igual_ao_valor():
    # freq(2)=2 exatamente igual ao valor -> deve ser aceito
    assert search([2, 2]) == 2


def test_r1_valor_limite_frequencia_uma_abaixo_do_valor():
    # freq(3)=2<3 -> não aceito
    assert search([3, 3]) == -1


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert search([3, 2, 3, 1, 2, 3]) == 3
    assert search([3, 3, 3, 2, 2, 1]) == 3


def test_r1_nao_retorna_valor_com_frequencia_insuficiente_mesmo_que_seja_maior():
    # 5 aparece 4 vezes (<5), 2 aparece 2 vezes (>=2) -> retorna 2
    assert search([5, 5, 5, 5, 2, 2]) == 2


def test_r1_maior_valor_valido_prevalece_sobre_menores():
    # 1 válido, 2 válido, 4 aparece 4 vezes -> retorna 4
    assert search([1, 2, 2, 4, 4, 4, 4]) == 4


def test_r1_lista_com_muitas_repeticoes_do_valor_1():
    # freq(1)=5>=1 e nenhum outro valor válido -> 1
    assert search([1, 1, 1, 1, 1]) == 1
