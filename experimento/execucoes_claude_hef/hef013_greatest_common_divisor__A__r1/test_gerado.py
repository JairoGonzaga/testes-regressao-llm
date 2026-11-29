import pytest

from alvo import greatest_common_divisor


# R1 — Retorna o máximo divisor comum (MDC) de dois inteiros a e b.

def test_r1_exemplo_docstring_primos_entre_si():
    # Exemplo da docstring: 3 e 5 são primos entre si, MDC = 1
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_mdc_25_15():
    # Exemplo da docstring: MDC(25, 15) = 5
    assert greatest_common_divisor(25, 15) == 5


def test_r1_ordem_dos_argumentos_nao_altera_resultado():
    # MDC é simétrico: MDC(a, b) == MDC(b, a)
    assert greatest_common_divisor(15, 25) == greatest_common_divisor(25, 15)
    assert greatest_common_divisor(5, 3) == greatest_common_divisor(3, 5)


def test_r1_um_dos_argumentos_divide_o_outro():
    # Se a divide b, então MDC(a, b) == a
    assert greatest_common_divisor(4, 12) == 4
    assert greatest_common_divisor(12, 4) == 4


def test_r1_argumentos_iguais():
    # MDC(a, a) == a
    assert greatest_common_divisor(7, 7) == 7
    assert greatest_common_divisor(100, 100) == 100


def test_r1_com_um_argumento_igual_a_um():
    # 1 é divisor de qualquer inteiro, logo MDC(1, b) == 1
    assert greatest_common_divisor(1, 17) == 1
    assert greatest_common_divisor(17, 1) == 1
    assert greatest_common_divisor(1, 1) == 1


def test_r1_resultado_e_inteiro():
    resultado = greatest_common_divisor(48, 18)
    assert isinstance(resultado, int)
    assert resultado == 6


def test_r1_resultado_divide_ambos_os_argumentos():
    # O MDC deve dividir ambos os operandos sem resto
    a, b = 462, 1071
    mdc = greatest_common_divisor(a, b)
    assert a % mdc == 0
    assert b % mdc == 0
    assert mdc == 21
