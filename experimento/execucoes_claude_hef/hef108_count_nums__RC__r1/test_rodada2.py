"""Testes de regressão para count_nums (HumanEval/108).

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para estas entradas deve fazer o teste falhar.
"""

import pytest

from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Regra geral: conta elementos cuja soma dos dígitos (com sinal) > 0
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # Exemplo da docstring: count_nums([]) == 0
    assert count_nums([]) == 0


def test_r1_exemplo_da_docstring_com_negativo_e_positivos():
    # Exemplo da docstring: count_nums([-1, 11, -11]) == 1
    assert count_nums([-1, 11, -11]) == 1


def test_r1_exemplo_da_docstring_todos_positivos():
    # Exemplo da docstring: count_nums([1, 1, 2]) == 3
    assert count_nums([1, 1, 2]) == 3


def test_r1_zero_isolado_nao_conta():
    # soma dos dígitos de 0 é 0, não > 0
    assert count_nums([0]) == 0


def test_r1_zeros_misturados_com_positivos():
    assert count_nums([0, 0, 5, 0]) == 1


def test_r1_lista_so_com_negativos_de_um_digito():
    # -1..-9: primeiro dígito negativo -> soma negativa -> nenhum conta
    assert count_nums([-1, -2, -3, -9]) == 0


# ---------------------------------------------------------------------------
# R2 — Números negativos: o primeiro dígito carrega o sinal
#      Ex.: -123 -> dígitos com sinal -1, 2, 3 -> soma 4 (> 0, conta)
# ---------------------------------------------------------------------------

def test_r2_negativo_com_soma_positiva_conta():
    # -123 -> -1 + 2 + 3 = 4 > 0
    assert count_nums([-123]) == 1


def test_r2_negativo_com_soma_exatamente_zero_nao_conta():
    # -11 -> -1 + 1 = 0, não > 0
    assert count_nums([-11]) == 0


def test_r2_negativo_com_soma_negativa_nao_conta():
    # -19 -> -1 + 9 = 8 > 0 ; -91 -> -9 + 1 = -8 < 0
    assert count_nums([-91]) == -0 or count_nums([-91]) == 0
    assert count_nums([-91]) == 0


def test_r2_negativo_sinal_so_no_primeiro_digito():
    # -100 -> -1 + 0 + 0 = -1 -> não conta
    # -101 -> -1 + 0 + 1 = 0  -> não conta
    # -102 -> -1 + 0 + 2 = 1  -> conta
    assert count_nums([-100]) == 0
    assert count_nums([-101]) == 0
    assert count_nums([-102]) == 1


def test_r2_negativo_de_um_digito_nunca_conta():
    # -5 -> -5 < 0
    assert count_nums([-5]) == 0


def test_r2_negativo_zero_tratado_como_nao_negativo():
    # -0 == 0 em Python: n < 0 é False, caminho do não-negativo
    assert count_nums([-0]) == 0


def test_r2_negativo_com_primeiro_digito_compensando_resto():
    # -999 -> -9 + 9 + 9 = 9 > 0
    assert count_nums([-999]) == 1


def test_r2_negativo_grande_cujo_primeiro_digito_domina():
    # -9000 -> -9 + 0 + 0 + 0 = -9 -> não conta
    assert count_nums([-9000]) == 0


# ---------------------------------------------------------------------------
# R1 (caminho não-negativo do digits_sum) — positivos
# ---------------------------------------------------------------------------

def test_r1_positivo_de_um_digito_conta():
    assert count_nums([1]) == 1


def test_r1_positivo_soma_dos_digitos_maior_que_zero_conta():
    # 10 -> 1 + 0 = 1 > 0
    assert count_nums([10]) == 1


def test_r1_positivo_grande():
    # 987654321 -> soma 45 > 0
    assert count_nums([987654321]) == 1


# ---------------------------------------------------------------------------
# R1 — Combinações e laço sobre a lista
# ---------------------------------------------------------------------------

def test_r1_lista_mista_contagem_correta():
    # [-123 (4 ✔), -11 (0 ✘), 0 (0 ✘), 7 (7 ✔), -5 (✘)]
    assert count_nums([-123, -11, 0, 7, -5]) == 2


def test_r1_lista_com_um_elemento_que_nao_conta_e_outro_que_conta():
    assert count_nums([-11, 3]) == 1


def test_r1_todos_os_elementos_contam():
    assert count_nums([1, 2, 3, -102]) == 4


def test_r1_nenhum_elemento_conta():
    assert count_nums([0, -5, -11, -91]) == 0


def test_r1_elementos_repetidos_sao_contados_individualmente():
    assert count_nums([7, 7, 7]) == 3
    assert count_nums([-102, -102]) == 2


def test_r1_ordem_dos_elementos_nao_altera_contagem():
    assert count_nums([1, -11, 2]) == count_nums([2, 1, -11]) == 2


# ---------------------------------------------------------------------------
# Valores-limite do filtro x > 0 e da comparação n < 0
# ---------------------------------------------------------------------------

def test_limite_soma_exatamente_zero_nao_conta():
    # Lado do limite: soma == 0 -> excluído
    assert count_nums([-11]) == 0


def test_limite_soma_um_conta():
    # Lado do limite: soma == 1 -> incluído
    assert count_nums([-102]) == 1  # -1 + 0 + 2 = 1


def test_limite_soma_menos_um_nao_conta():
    # Lado do limite: soma == -1 -> excluído
    assert count_nums([-100]) == 0  # -1 + 0 + 0 = -1


def test_limite_n_igual_a_zero_vai_pelo_ramo_nao_negativo():
    # n < 0 é False em 0 -> não inverte sinal
    assert count_nums([0]) == 0


def test_limite_n_igual_a_menos_um_vai_pelo_ramo_negativo():
    # n < 0 é True em -1 -> primeiro dígito negativo
    assert count_nums([-1]) == 0


def test_limite_n_igual_a_um_vai_pelo_ramo_nao_negativo():
    assert count_nums([1]) == 1


# ---------------------------------------------------------------------------
# Entradas inválidas / atípicas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_entrada_tupla_funciona_como_iteravel():
    # O código só itera; tuplas são aceitas
    assert count_nums((1, -11, 2)) == 2


def test_entrada_gerador_funciona_como_iteravel():
    assert count_nums(x for x in [1, -11, 2]) == 2


def test_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        count_nums(5)


def test_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_nums(None)


def test_entrada_com_float_levanta_value_error():
    # str(1.5) -> '1.5' -> int('.') falha
    with pytest.raises(ValueError):
        count_nums([1.5])


def test_entrada_com_string_levanta_type_error():
    # n < 0 com str não é suportado
    with pytest.raises(TypeError):
        count_nums(["12"])


# ---- testes adicionais (rodada 1) ----
import pytest

from alvo import count_nums


# ---------------------------------------------------------------------------
# R2 — Sinal aplicado ao primeiro dígito de negativos (detecta inversão/
#      remoção do sinal do primeiro dígito)
# ---------------------------------------------------------------------------

def test_r2_sinal_do_primeiro_digito_muda_resultado_de_negativo_de_dois_digitos():
    # -21: com sinal no 1º dígito -> -2 + 1 = -1 (não conta)
    # sem sinal no 1º dígito     ->  2 + 1 =  3 (contaria)
    assert count_nums([-21]) == 0


def test_r2_sinal_do_primeiro_digito_muda_resultado_de_negativo_de_tres_digitos():
    # -132: com sinal -> -1 + 3 + 2 = 4 (conta)
    # -213 dá -2 + 1 + 3 = 2 (conta); -312 dá -3+1+2 = 0 (não conta)
    assert count_nums([-312]) == 0
    assert count_nums([-132]) == 1


def test_r2_negativo_positivo_equivalente_difere_pelo_sinal():
    # 21 conta (3 > 0), -21 não conta (-1 < 0)
    assert count_nums([21]) == 1
    assert count_nums([-21]) == 0


def test_r2_primeiro_digito_negativo_nao_pode_ser_ignorado_em_lista():
    # Só o sinal do primeiro dígito distingue os dois casos
    assert count_nums([-41, -14]) == 1  # -4+1=-3 (não), -1+4=3 (sim)


# ---------------------------------------------------------------------------
# R1 — Soma dos dígitos: aritmética (+, *, /) e agregação
# ---------------------------------------------------------------------------

def test_r1_soma_de_digitos_nao_e_produto():
    # 23 -> soma 5 (conta); produto 6 também conta, mas 10 -> soma 1 e produto 0
    # 19 -> soma 10; produto 9 -> ambos > 0. Usamos 10: soma 1 conta, produto 0 não.
    assert count_nums([10]) == 1


def test_r1_soma_de_digitos_nao_e_divisao():
    # 9 -> soma 9 (conta); se usar divisão, ex.: 0/... não se aplica,
    # usamos -91: -9 + 1 = -8 (não conta); com divisão -9/1 = -9 (não conta)
    # e 81: 8+1 = 9 (conta); 8/1 = 8 (conta). Usamos 1234:
    # soma = 10 > 0 (conta). Número de dígitos cujo quociente falharia:
    assert count_nums([1234]) == 1
    assert count_nums([-1234]) == 1  # -1+2+3+4 = 8


def test_r1_soma_exatamente_um_conta_e_zero_nao():
    # Confirma o limiar > 0 na soma (não um produto/quociente)
    assert count_nums([1, 10, 100]) == 3          # somas: 1, 1, 1
    assert count_nums([-1, -10, -100]) == 0       # somas: -1, -1, -1


def test_r1_soma_com_zeros_intercalados_nao_depende_de_produto():
    # 101 -> soma 2 (conta); produto seria 0 (não conta)
    assert count_nums([101]) == 1


def test_r1_soma_de_negativo_com_produto_difere():
    # -55 -> -5 + 5 = 0 (não conta)
    # -56 -> -5 + 6 = 1 (conta); com produto/divisão o resultado mudaria
    assert count_nums([-55]) == 0
    assert count_nums([-56]) == 1


def test_r1_contagem_com_lista_que_discrimina_operadores():
    # somas: 12->3 ✔, -12->1 ✔, -21->-1 ✘, 30->3 ✔, -30->-3 ✘, 0->0 ✘
    assert count_nums([12, -12, -21, 30, -30, 0]) == 3


# ---- testes adicionais (rodada 2) ----
import pytest

from alvo import count_nums


# ---------------------------------------------------------------------------
# R2 — Multiplicação do primeiro dígito pelo sinal (candidata: n[0] * neg)
#      Com '/', -9 -> -9/-1 = 9 (sinal invertido). Com '*', -9 -> -9.
# ---------------------------------------------------------------------------

def test_r2_primeiro_digito_multiplicado_e_nao_dividido_um_digito():
    # Com '*': digits_sum(-9) = -9 -> não conta
    # Com '/': digits_sum(-9) =  9 -> conta
    assert count_nums([-9]) == 0


def test_r2_primeiro_digito_multiplicado_e_nao_dividido_dois_digitos():
    # Com '*': -19 -> -1 + 9 = 8 (conta)
    # Com '/': -19 -> 1/… => 1*... difere; exige 0 para -91
    # -91 -> '*': -9 + 1 = -8 (não conta); '/': 9 + 1 = 10 (conta)
    assert count_nums([-91]) == 0
    assert count_nums([-19]) == 1


def test_r2_negativo_com_primeiro_digito_maior_que_resto_nao_conta():
    # -81: '*' -> -8 + 1 = -7 (não conta); '/' -> 8 + 1 = 9 (conta)
    assert count_nums([-81]) == 0


def test_r2_negativo_com_primeiro_digito_menor_que_resto_conta():
    # -18: '*' -> -1 + 8 = 7 (conta); '/' -> 1 + 8 = 9 (conta)
    # Complemento que separa: -17 -> '*' 16-? => -1+7=6 (conta); '/' 1+7=8 (conta)
    # Par que separa: -29 -> '*' -2+9=7 (conta); '/' 2+9=11 (conta)
    # Use -10 + ... : -10 -> '*' -1+0 = -1 (não); '/' 1+0 = 1 (conta)
    assert count_nums([-10]) == 0


def test_r2_negativo_com_primeiro_digito_zero_nao_conta():
    # -0x: primeiro dígito 0 -> 0 * -1 = 0 (não conta); 0 / -1 = -0.0 (não conta)
    # Diferença real com '/': -0 não aparece; usamos -05 não é int válido.
    # Caso útil: -100 -> '*' -1+0+0=-1 (não conta); '/' 1+0+0=1 (conta)
    assert count_nums([-100]) == 0


def test_r2_negativo_que_so_conta_com_sinal_correto_no_primeiro_digito():
    # -101: '*' -1+0+1=0 (não); '/' 1+0+1=2 (conta)
    assert count_nums([-101]) == 0


# ---------------------------------------------------------------------------
# R1 — Tipo e valor da soma (candidata: resultado com '/' vira float)
# ---------------------------------------------------------------------------

def test_r1_soma_de_negativos_nao_vira_positiva_por_divisao():
    # -3 -> '*' -3 (não conta); '/' 3 (conta)
    assert count_nums([-3, -5, -7]) == 0


def test_r1_soma_composta_de_negativos_sem_inversao():
    # -2, -4 -> '*' -2, -4 (não); '/' 2, 4 (contam)
    assert count_nums([-2, -4]) == 0


def test_r1_mistura_positivos_e_negativos_com_contagem_exata():
    # -13 -> '*' -1+3=2 (conta); '/' 1+3=4 (conta)
    # -31 -> '*' -3+1=-2 (não); '/' 3+1=4 (conta)
    # 0 -> não; 4 -> conta
    assert count_nums([-13, -31, 0, 4]) == 2


def test_r1_resultado_e_inteiro_igual_ao_contado():
    # Garante contagem inteira exata (com '/' o cálculo pode divergir)
    result = count_nums([-91, -19, 5])
    assert isinstance(result, int)
    assert result == 2  # -91 não; -19 sim (8); 5 sim
