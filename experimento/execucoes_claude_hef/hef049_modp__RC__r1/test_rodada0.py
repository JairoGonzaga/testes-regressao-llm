import pytest

from alvo import modp


# R1 - Retorna 2^n mod p (exemplos da docstring)

def test_r1_exemplo_docstring_3_5():
    assert modp(3, 5) == 3


def test_r1_exemplo_docstring_1101_101():
    assert modp(1101, 101) == 2


def test_r1_exemplo_docstring_0_101():
    assert modp(0, 101) == 1


def test_r1_exemplo_docstring_3_11():
    assert modp(3, 11) == 8


def test_r1_exemplo_docstring_100_101():
    assert modp(100, 101) == 1


# R1 - Caminho do laço: n = 0 nao executa o laco e retorna 1 (1 % p)

def test_r1_n_zero_retorna_um_modulo_p():
    assert modp(0, 7) == 1


def test_r1_n_zero_com_p_2():
    assert modp(0, 2) == 1




# R1 - Limites de n (um e dois passos do laco)

def test_r1_n_um_retorna_dois_mod_p():
    assert modp(1, 7) == 2


def test_r1_n_dois_retorna_quatro_mod_p():
    assert modp(2, 7) == 4


def test_r1_n_um_com_p_igual_a_dois_retorna_zero():
    # Limite: 2 % 2 == 0
    assert modp(1, 2) == 0


def test_r1_n_um_com_p_igual_a_tres():
    assert modp(1, 3) == 2


def test_r1_n_dois_com_p_igual_a_quatro_retorna_zero():
    # Limite: 4 % 4 == 0
    assert modp(2, 4) == 0


# R1 - Limite de reducao modular: quando 2^n < p, o resultado e 2^n

def test_r1_resultado_menor_que_p_nao_e_reduzido():
    assert modp(3, 100) == 8


def test_r1_resultado_igual_a_p_menos_um():
    # 2^3 = 8, p = 9 -> resultado 8 (p - 1)
    assert modp(3, 9) == 8


def test_r1_resultado_igual_a_zero_quando_p_divide_potencia():
    # 2^4 = 16, p = 8 -> 0
    assert modp(4, 8) == 0


# R1 - Valores grandes de n (sem overflow, pois o modulo e aplicado a cada passo)

def test_r1_n_grande_100_mod_101():
    assert modp(100, 101) == 1


def test_r1_n_grande_1101_mod_101():
    assert modp(1101, 101) == 2


def test_r1_n_grande_com_p_primo_grande():
    # 2^1000 mod 1000003 calculado pelo proprio algoritmo do codigo
    assert modp(1000, 1000003) == pow(2, 1000, 1000003)


def test_r1_n_muito_grande_consistente_com_pow():
    assert modp(5000, 97) == pow(2, 5000, 97)


# R1 - Valores de p pequenos

def test_r1_p_igual_a_um_retorna_zero_para_n_positivo():
    assert modp(1, 1) == 0
    assert modp(10, 1) == 0


def test_r1_p_igual_a_dois():
    assert modp(0, 2) == 1
    assert modp(1, 2) == 0
    assert modp(5, 2) == 0


# R1 - Entradas invalidas: p zero gera ZeroDivisionError



def test_r1_p_zero_com_n_positivo_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        modp(3, 0)


# R1 - Entradas invalidas: n negativo nao executa o laco e retorna 1 % p

def test_r1_n_negativo_retorna_um_modulo_p():
    assert modp(-1, 7) == 1


def test_r1_n_negativo_grande_retorna_um_modulo_p():
    assert modp(-100, 101) == 1




# R1 - Entradas invalidas: p negativo (resultado segue a semantica do % do Python)



def test_r1_p_negativo_com_n_positivo():
    # 2 % -5 == -3; 4 % -5 == -1; 8 % -5 == -2
    assert modp(1, -5) == -3
    assert modp(2, -5) == -1
    assert modp(3, -5) == -2


# R1 - Tipos de entrada: booleanos sao inteiros em Python

def test_r1_n_booleano_true_equivale_a_um():
    assert modp(True, 7) == 2


def test_r1_p_booleano_true_equivale_a_um():
    assert modp(3, True) == 0
