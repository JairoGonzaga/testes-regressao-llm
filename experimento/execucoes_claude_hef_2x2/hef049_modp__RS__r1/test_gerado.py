import pytest

from alvo import modp


# R1 — Retorna 2^n mod p (exemplos da docstring)

def test_r1_docstring_exemplo_3_5():
    assert modp(3, 5) == 3


def test_r1_docstring_exemplo_1101_101():
    assert modp(1101, 101) == 2


def test_r1_docstring_exemplo_0_101():
    assert modp(0, 101) == 1


def test_r1_docstring_exemplo_3_11():
    assert modp(3, 11) == 8


def test_r1_docstring_exemplo_100_101():
    assert modp(100, 101) == 1


# R1 — Caminho do laço: n = 0 não executa o corpo do laço e retorna 1 (1 % p)

def test_r1_n_zero_retorna_1_mod_p():
    assert modp(0, 7) == 1


def test_r1_n_zero_com_p_1_retorna_0():
    # 1 % 1 == 0: o valor inicial 1 passa pelo módulo mesmo sem iterações
    assert modp(0, 1) == 0


def test_r1_n_zero_com_p_2():
    assert modp(0, 2) == 1


# R1 — Valores-limite de n: 1 iteração

def test_r1_n_um_p_grande():
    assert modp(1, 1000) == 2


def test_r1_n_um_com_p_2_retorna_0():
    # 2 % 2 == 0
    assert modp(1, 2) == 0


def test_r1_n_um_com_p_3():
    assert modp(1, 3) == 2


# R1 — Valor-limite de p: p = 1 faz qualquer resultado ser 0 (após pelo menos 1 iteração)

def test_r1_p_um_n_positivo_retorna_0():
    assert modp(1, 1) == 0
    assert modp(5, 1) == 0
    assert modp(100, 1) == 0


def test_r1_p_um_n_zero_retorna_0():
    assert modp(0, 1) == 0


# R1 — Potências de 2 menores que p (sem redução modular efetiva)

def test_r1_potencias_de_2_menores_que_p():
    assert modp(1, 10) == 2
    assert modp(2, 10) == 4
    assert modp(3, 10) == 8


# R1 — Redução modular ocorre a cada iteração (não só no final)

def test_r1_reducao_a_cada_iteracao_evita_overflow_logico():
    # 2^10 = 1024; 1024 % 7 = 2
    assert modp(10, 7) == 2
    # 2^20 = 1048576; 1048576 % 1000 = 576
    assert modp(20, 1000) == 576


def test_r1_multiplas_reducoes_sucessivas():
    # Resultado deve coincidir com pow(2, n, p) para vários pares
    for n in range(0, 40):
        for p in (2, 3, 5, 7, 11, 13, 101):
            assert modp(n, p) == pow(2, n, p), (n, p)


# R1 — Valores grandes de n (laço longo, sem estouro)

def test_r1_n_grande_100():
    assert modp(100, 101) == 1


def test_r1_n_grande_1101():
    assert modp(1101, 101) == 2


def test_r1_n_grande_2000_p_primo():
    assert modp(2000, 1000003) == pow(2, 2000, 1000003)


# R1 — Resultado sempre no intervalo [0, p-1] para p > 0

@pytest.mark.parametrize("p", [2, 3, 5, 7, 11, 101])
def test_r1_resultado_dentro_do_intervalo(p):
    for n in range(0, 50):
        r = modp(n, p)
        assert 0 <= r < p


# R1 — Retorno é inteiro

def test_r1_retorno_e_int():
    assert isinstance(modp(10, 7), int)
    assert isinstance(modp(0, 5), int)


# R1 — Entradas inválidas: p = 0 causa ZeroDivisionError se houver iteração

def test_r1_p_zero_com_n_positivo_levanta_zero_division():
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_com_n_zero_retorna_1():
    # Sem iterações não há módulo; o código atual retorna 1 (valor inicial)
    assert modp(0, 0) == 1


# R1 — Entradas inválidas: n negativo não executa o laço, retorna 1 % p

def test_r1_n_negativo_retorna_1_mod_p():
    assert modp(-1, 5) == 1
    assert modp(-100, 101) == 1


def test_r1_n_negativo_com_p_1_retorna_0():
    assert modp(-3, 1) == 0


def test_r1_n_negativo_com_p_negativo_retorna_1_mod_p():
    # 1 % -5 == -4 em Python; comportamento atual é retornar esse valor
    assert modp(-2, -5) == -4


# R1 — Entradas inválidas: p negativo com n positivo

def test_r1_p_negativo_com_n_positivo():
    # Operações com módulo negativo em Python produzem resultado não positivo
    assert modp(1, -5) == 2 % -5
    assert modp(3, -5) == 8 % -5
