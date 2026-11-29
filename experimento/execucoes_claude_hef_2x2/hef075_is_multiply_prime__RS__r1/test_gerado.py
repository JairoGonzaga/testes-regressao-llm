import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Retorna True se a entrada for o produto de 3 primos (i*j*k, primos
#      i, j, k em [2, 100]), False caso contrário. Entrada menor que 100.
# ---------------------------------------------------------------------------


# Caminho: is_prime retorna False (n divisível por algum j em range(2, n))
# e is_prime retorna True (sem divisores).

def test_r1_is_prime_rejeita_composto_via_divisor_menor():
    # 4 é composto (divisível por 2): laço de is_prime retorna False.
    # Não deve ser usado como fator, então 4 * 3 * 5 = 60 deve ser False?
    # Não: 60 = 2*2*3*5 não é produto de exatamente 3 primos -> False.
    assert is_multiply_prime(60) is False


def test_r1_is_prime_aceita_primo_pequeno_como_fator():
    # 2 é primo (range(2,2) vazio -> True). 2*2*2 = 8.
    assert is_multiply_prime(8) is True


def test_r1_caso_exemplo_docstring_30_true():
    # Exemplo explícito da docstring: 30 = 2 * 3 * 5.
    assert is_multiply_prime(30) is True


# Caminho: nenhum laço encontra i*j*k == a -> return False final.

def test_r1_retorna_false_quando_nao_ha_triplo_primo():
    # 1 não é produto de primos.
    assert is_multiply_prime(1) is False


def test_r1_retorna_false_para_produto_de_dois_primos():
    # 6 = 2 * 3: só dois primos, nenhum terceiro fator possível.
    assert is_multiply_prime(6) is False


def test_r1_retorna_false_para_primo_simples():
    # 7 é primo, não é produto de 3 primos.
    assert is_multiply_prime(7) is False


def test_r1_retorna_false_para_zero():
    # 0 nunca é igual a i*j*k com i,j,k >= 2.
    assert is_multiply_prime(0) is False


def test_r1_retorna_false_para_negativo():
    # Valores negativos nunca são produto de primos positivos.
    assert is_multiply_prime(-30) is False


# Limite inferior do laço: range(2, 101) inicia em 2 (1 não é testado).

def test_r1_limite_inferior_produto_minimo_2_2_2_true():
    # Menor produto válido de três primos: 2*2*2 = 8.
    assert is_multiply_prime(8) is True


def test_r1_limite_abaixo_do_minimo_7_false():
    # Valor logo abaixo do menor produto válido (8) não tem representação.
    assert is_multiply_prime(7) is False


# Limite superior do laço: range(2, 101) inclui 100, mas 100 não é primo.

def test_r1_limite_superior_99_false_ou_true_conforme_codigo():
    # 99 = 3 * 3 * 11 -> os três são primos, então True.
    assert is_multiply_prime(99) is True


def test_r1_valor_maior_que_100_nao_representavel_false():
    # Acima do limite da especificação; nenhum i*j*k com primos <= 100 gera 101 ou mais
    # neste formato com fator 101 (fora do range). 101 é primo, não é produto -> False.
    assert is_multiply_prime(101) is False


def test_r1_produto_maximo_representavel_true():
    # Maior produto de três primos <= 100 usado pelo laço: 97*97*97 excede 100,
    # mas o laço testa a == i*j*k sem restrição do resultado. 97*89*83 é válido.
    assert is_multiply_prime(97 * 89 * 83) is True


# Caminho: is_prime(i) falso -> continue (i composto é ignorado).

def test_r1_fator_composto_ignorado_12_false():
    # 12 = 2*2*3: é produto de primos, mas com repetição de 2 e 3 -> True
    # porque i=2, j=2, k=3 são todos primos.
    assert is_multiply_prime(12) is True


def test_r1_composto_nao_gera_resultado_falso_positivo_4_false():
    # 4 = 2*2 é produto de dois primos; nenhum triplo de primos gera 4.
    assert is_multiply_prime(4) is False


# Caminho: is_prime(j) falso -> continue no laço de j.
# Caminho: is_prime(k) falso -> continue no laço de k.

def test_r1_composto_em_segundo_fator_nao_contamina_resultado():
    # 2*4*3 = 24 deve ser True porque existe (2,2,6)? Não: 6 é composto.
    # Triplos primos para 24: não existe (2*2*6, 2*3*4) -> False.
    assert is_multiply_prime(24) is False


def test_r1_composto_em_terceiro_fator_nao_contamina_resultado():
    # 2*3*9 = 54: 9 é composto; triplos primos de 54 não existem -> False.
    assert is_multiply_prime(54) is False


# Caminho: return True dentro do laço de k (i*j*k == a).

def test_r1_retorno_true_imediato_ao_encontrar_triplo():
    # 2*3*5 = 30: primeiro triplo encontrado retorna True.
    assert is_multiply_prime(30) is True


def test_r1_triplo_repetido_primo_true():
    # 5*5*5 = 125 > 100, mas a função não limita a entrada: 5*5*5 retornado True.
    assert is_multiply_prime(125) is True


def test_r1_triplo_com_mesmo_primo_2_2_3_true():
    # 2*2*3 = 12: fatores repetidos ainda são válidos para o código.
    assert is_multiply_prime(12) is True


# Entradas inválidas / de tipo: o código não as trata explicitamente.

def test_r1_float_inteiro_equivalente_30_0_true():
    # 30.0 == 30 em Python, então o comportamento coincide com o inteiro.
    assert is_multiply_prime(30.0) is True


def test_r1_float_nao_inteiro_false():
    # 30.5 nunca é igual a um produto inteiro de primos -> False.
    assert is_multiply_prime(30.5) is False
