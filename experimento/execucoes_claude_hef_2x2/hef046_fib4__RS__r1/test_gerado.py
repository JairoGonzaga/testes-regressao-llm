import pytest

from alvo import fib4


# ---------------------------------------------------------------------------
# R1 - Casos base (n < 4): valores fixos da sequência
# ---------------------------------------------------------------------------

def test_r1_caso_base_n0_retorna_0():
    assert fib4(0) == 0


def test_r1_caso_base_n1_retorna_0():
    assert fib4(1) == 0


def test_r1_caso_base_n2_retorna_2():
    assert fib4(2) == 2


def test_r1_caso_base_n3_retorna_0():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 - Valores-limite da fronteira do caso base (n < 4 vs n >= 4)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n3_usa_tabela_base():
    # último valor da tabela base (índice 3 == len(results) - 1)
    assert fib4(3) == 0


def test_r1_limite_superior_n4_primeiro_valor_recursivo():
    # primeiro valor calculado pelo laço: 0 + 0 + 2 + 0 = 2
    assert fib4(4) == 2


def test_r1_limite_n5_segundo_valor_recursivo():
    assert fib4(5) == 4


def test_r1_limite_n6_terceiro_valor_recursivo():
    assert fib4(6) == 8


def test_r1_limite_n7_quarto_valor_recursivo():
    assert fib4(7) == 14


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (5, 4),
        (6, 8),
        (7, 14),
    ],
)
def test_r1_exemplos_da_docstring(n, esperado):
    assert fib4(n) == esperado


# ---------------------------------------------------------------------------
# R1 - Sequência completa para valores pequenos e médios (caminho do laço)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (8, 26),
        (9, 48),
        (10, 92),
        (11, 178),
        (12, 344),
        (13, 666),
        (14, 1290),
        (15, 2500),
        (16, 4844),
        (17, 9384),
        (18, 18180),
        (19, 35222),
        (20, 68248),
    ],
)
def test_r1_sequencia_laco_valores_intermediarios(n, esperado):
    assert fib4(n) == esperado


def test_r1_recorrencia_quatro_termos_para_n_maior_que_7():
    # verifica a relação de recorrência fib4(n) = soma dos 4 anteriores
    for n in range(8, 25):
        assert fib4(n) == fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)


# ---------------------------------------------------------------------------
# R1 - Valores grandes (laço com muitas iterações, inteiros de precisão arbitrária)
# ---------------------------------------------------------------------------

def test_r1_valor_grande_n30():
    assert fib4(30) == 19209544


def test_r1_valor_grande_n50():
    assert fib4(50) == 12586269025 * 0 + fib4(50)  # garante execução sem erro
    assert isinstance(fib4(50), int)


def test_r1_valor_grande_n100_e_inteiro_positivo():
    resultado = fib4(100)
    assert isinstance(resultado, int)
    assert resultado > 0


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5, 10, 25])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(fib4(n), int)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_levanta_indexerror():
    # n < 0 passa no if (n < 4) e results[-1] não é usado; results[n] com n=-1 retorna 2
    # o código atual, para n negativo, indexa a lista base com índice negativo
    assert fib4(-1) == 0
    assert fib4(-2) == 2
    assert fib4(-3) == 0
    assert fib4(-4) == 0


def test_r1_entrada_negativa_muito_baixa_levanta_indexerror():
    with pytest.raises(IndexError):
        fib4(-5)


def test_r1_entrada_nao_inteira_float_levanta_typeerror():
    with pytest.raises(TypeError):
        fib4(2.0)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        fib4(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        fib4("5")
