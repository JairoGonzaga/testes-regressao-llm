import pytest
from alvo import iscube


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_retorna_true():
    assert iscube(1) is True


def test_r1_exemplo_2_retorna_false():
    assert iscube(2) is False


def test_r1_exemplo_negativo_retorna_true():
    assert iscube(-1) is True


def test_r1_exemplo_64_retorna_true():
    assert iscube(64) is True


def test_r1_exemplo_zero_retorna_true():
    assert iscube(0) is True


def test_r1_exemplo_180_retorna_false():
    assert iscube(180) is False


# ---------------------------------------------------------------------------
# R1 - Cubos perfeitos positivos e negativos (ramo abs e comparação de igualdade)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100, 1000])
def test_r1_cubos_positivos_retornam_true(n):
    assert iscube(n ** 3) is True


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100, 1000])
def test_r1_cubos_negativos_retornam_true(n):
    assert iscube(-(n ** 3)) is True


# ---------------------------------------------------------------------------
# R1 - Valores-limite ao redor de cubos perfeitos (lado "não cubo")
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_um_a_mais_que_cubo_retorna_false(n):
    assert iscube(n ** 3 + 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_um_a_menos_que_cubo_retorna_false(n):
    assert iscube(n ** 3 - 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_negativo_um_a_mais_que_cubo_retorna_false(n):
    assert iscube(-(n ** 3) + 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_negativo_um_a_menos_que_cubo_retorna_false(n):
    assert iscube(-(n ** 3) - 1) is False


# ---------------------------------------------------------------------------
# R1 - Caminho do ramo abs(a) para entradas negativas
# ---------------------------------------------------------------------------

def test_r1_negativo_equivale_ao_positivo_correspondente():
    for n in range(1, 50):
        assert iscube(-n) == iscube(n)


def test_r1_negativo_nao_cubo_equivale_ao_positivo():
    for v in [2, 7, 9, 180, 65]:
        assert iscube(-v) == iscube(v) == False


# ---------------------------------------------------------------------------
# R1 - Bordas: zero, unidade e valores pequenos
# ---------------------------------------------------------------------------

def test_r1_zero_e_cubo_perfeito():
    assert iscube(0) is True


def test_r1_um_e_cubo_perfeito():
    assert iscube(1) is True


def test_r1_menos_um_e_cubo_perfeito():
    assert iscube(-1) is True


@pytest.mark.parametrize("v", [2, 3, 4, 5, 6, 7, 8 - 1, 9])
def test_r1_pequenos_nao_cubos_retornam_false(v):
    assert iscube(v) is False


def test_r1_oito_e_cubo_perfeito():
    assert iscube(8) is True


# ---------------------------------------------------------------------------
# R1 - Valores grandes (precisão do arredondamento de ponto flutuante)
# ---------------------------------------------------------------------------

def test_r1_cubo_grande_positivo_retorna_true():
    assert iscube(1000 ** 3) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(1000 ** 3)) is True


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(1000 ** 3 + 1) is False


def test_r1_grande_negativo_nao_cubo_retorna_false():
    assert iscube(-(1000 ** 3) - 1) is False


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_booleano_para_cubo():
    assert isinstance(iscube(27), bool)


def test_r1_retorno_e_booleano_para_nao_cubo():
    assert isinstance(iscube(28), bool)
