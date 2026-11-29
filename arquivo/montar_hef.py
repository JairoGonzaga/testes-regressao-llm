"""Converte 10 tarefas do HumanEvalFix (bigcode/humanevalpack, licença MIT) no formato A/B.

Para cada função: regras.md (R1..Rn escritas a partir da docstring), referencia.py
(canonical_solution), defeitos/d1_humanevalfix.py (buggy_solution: bug HUMANO), gabarito.json
(casos do teste oficial + casos extras por regra; esperado = executar a referência) e mutantes.

Uso:
  python -X utf8 montar_hef.py <poc_real>            # escreve as pastas e gera mutantes
  python -X utf8 montar_hef.py <poc_real> --equiv    # teste diferencial dos sobreviventes
"""
import copy
import importlib.util
import json
import random
import subprocess
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RAIZ))
from nucleo.plano import PlanoInvalido, para_codigo, para_python  # noqa: E402

PLANETAS = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")

F = {}  # nome -> especificação

# ---------------------------------------------------------------------------------------- pluck
F["pluck"] = dict(
    task="Python/68", bug_type="variable misuse", assinatura="def pluck(arr) -> list",
    titulo="Recebe uma lista de inteiros não negativos (nós de um galho) e \"colhe\" um nó: o de menor valor par.",
    regras={
        "R1": "Retorna `[valor, índice]`, onde `valor` é o menor número PAR de `arr` e `índice` é a sua "
              "posição em `arr` (contando de 0). Ex.: `pluck([4, 2, 3])` → `[2, 1]`.",
        "R2": "Se o menor valor par aparece mais de uma vez, usa a ocorrência de MENOR índice. "
              "Ex.: `pluck([5, 4, 8, 4, 8])` → `[4, 1]`.",
        "R3": "Se `arr` está vazia ou não tem nenhum valor par, retorna `[]`.",
        "R4": "0 é par e pode ser o menor valor. Ex.: `pluck([5, 0, 3, 0, 4, 2])` → `[0, 1]`.",
    },
    fora=["Valores negativos ou não inteiros."],
    resumos={"R1": "[menor par, índice]", "R2": "empate: menor índice", "R3": "sem par ou vazia: []", "R4": "zero é par"},
    referencia='''def pluck(arr):
    if(len(arr) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, arr))
    if(evens == []): return []
    return [min(evens), arr.index(min(evens))]
''',
    defeito='''def pluck(arr):
    if(len(arr) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, arr))
    if(evens == []): return []
    return [arr.index(min(evens)), min(evens)]
''',
    casos=[("R1", "normal", [[4, 2, 3]]), ("R1", "normal", [[1, 2, 3]]), ("R1", "normal", [[7, 6, 7, 1]]),
           ("R1", "normal", [[9, 8, 10, 4, 7]]), ("R1", "fronteira", [[2]]), ("R1", "normal", [[3, 5, 12]]),
           ("R2", "normal", [[5, 4, 8, 4, 8]]), ("R2", "normal", [[6, 2, 2]]), ("R2", "normal", [[1, 10, 3, 10]]),
           ("R3", "fronteira", [[]]), ("R3", "normal", [[7, 9, 7, 1]]), ("R3", "fronteira", [[1]]),
           ("R4", "normal", [[5, 0, 3, 0, 4, 2]]), ("R4", "normal", [[1, 2, 3, 0, 5, 3]]), ("R4", "fronteira", [[0]])],
    gerador=lambda r: ([r.randint(0, 12) for _ in range(r.randint(0, 8))],),
)

# -------------------------------------------------------------------------------------- hex_key
F["hex_key"] = dict(
    task="Python/78", bug_type="value misuse", assinatura="def hex_key(num) -> int",
    titulo="Recebe um número hexadecimal como string e conta quantos dos seus dígitos são primos.",
    regras={
        "R1": "Conta quantos caracteres de `num` são dígitos hexadecimais cujo valor é primo: `2`, `3`, `5`, "
              "`7`, `B` (= 11) e `D` (= 13). Cada ocorrência conta. Ex.: `hex_key(\"1077E\")` → `2`.",
        "R2": "Os demais dígitos (`0`, `1`, `4`, `6`, `8`, `9`, `A`, `C`, `E`, `F`) não contam. "
              "Ex.: `hex_key(\"AB\")` → `1`.",
        "R3": "String vazia → `0`.",
    },
    fora=["Letras minúsculas ou caracteres que não são dígitos hexadecimais (a entrada é sempre válida)."],
    resumos={"R1": "conta 2,3,5,7,B,D", "R2": "outros dígitos não contam", "R3": "vazia: 0"},
    referencia='''def hex_key(num):
    primes = ('2', '3', '5', '7', 'B', 'D')
    total = 0
    for i in range(0, len(num)):
        if num[i] in primes:
            total += 1
    return total
''',
    defeito='''def hex_key(num):
    primes = ('2', '3', '5', '7', 'B', 'D')
    total = 1
    for i in range(0, len(num)):
        if num[i] in primes:
            total += 1
    return total
''',
    casos=[("R1", "normal", ["1077E"]), ("R1", "normal", ["ABED1A33"]), ("R1", "normal", ["2020"]),
           ("R1", "normal", ["123456789ABCDEF0"]), ("R1", "normal", ["112233445566778899AABBCCDDEEFF00"]),
           ("R1", "normal", ["BD"]), ("R1", "fronteira", ["7"]), ("R1", "normal", ["DDDD"]),
           ("R1", "normal", ["5F3"]),
           ("R2", "normal", ["AB"]), ("R2", "normal", ["0146"]), ("R2", "normal", ["89ACEF"]),
           ("R2", "fronteira", ["1"]),
           ("R3", "fronteira", [""])],
    gerador=lambda r: ("".join(r.choice("0123456789ABCDEF") for _ in range(r.randint(0, 10))),),
)

# ------------------------------------------------------------------------ numerical_letter_grade
F["numerical_letter_grade"] = dict(
    task="Python/81", bug_type="excess logic", assinatura="def numerical_letter_grade(grades) -> list",
    titulo="Converte uma lista de GPAs (notas de 0.0 a 4.0) em conceitos por letra.",
    regras={
        "R1": "Retorna uma lista com um conceito (string) para cada GPA de `grades`, na mesma ordem. "
              "Lista vazia → `[]`.",
        "R2": "GPA igual a 4.0 → `\"A+\"`.",
        "R3": "Faixas, verificadas de cima para baixo (o limite é EXCLUSIVO): `> 3.7` → `\"A\"`; "
              "`> 3.3` → `\"A-\"`; `> 3.0` → `\"B+\"`; `> 2.7` → `\"B\"`; `> 2.3` → `\"B-\"`; "
              "`> 2.0` → `\"C+\"`; `> 1.7` → `\"C\"`; `> 1.3` → `\"C-\"`; `> 1.0` → `\"D+\"`; "
              "`> 0.7` → `\"D\"`; `> 0.0` → `\"D-\"`. Um valor exatamente no limite cai na faixa de baixo "
              "(ex.: 3.7 → `\"A-\"`, 1.0 → `\"D\"`).",
        "R4": "GPA igual a 0.0 → `\"E\"`.",
    },
    fora=["GPA negativo ou maior que 4.0."],
    resumos={"R1": "um conceito por GPA", "R2": "4.0 = A+", "R3": "faixas com limite exclusivo", "R4": "0.0 = E"},
    referencia='''def numerical_letter_grade(grades):
    letter_grade = []
    for gpa in grades:
        if gpa == 4.0:
            letter_grade.append("A+")
        elif gpa > 3.7:
            letter_grade.append("A")
        elif gpa > 3.3:
            letter_grade.append("A-")
        elif gpa > 3.0:
            letter_grade.append("B+")
        elif gpa > 2.7:
            letter_grade.append("B")
        elif gpa > 2.3:
            letter_grade.append("B-")
        elif gpa > 2.0:
            letter_grade.append("C+")
        elif gpa > 1.7:
            letter_grade.append("C")
        elif gpa > 1.3:
            letter_grade.append("C-")
        elif gpa > 1.0:
            letter_grade.append("D+")
        elif gpa > 0.7:
            letter_grade.append("D")
        elif gpa > 0.0:
            letter_grade.append("D-")
        else:
            letter_grade.append("E")
    return letter_grade
''',
    defeito=None,  # = referência com "E" -> "E+" (montado abaixo)
    casos=[("R1", "normal", [[4.0, 3, 1.7, 2, 3.5]]), ("R1", "fronteira", [[]]),
           ("R1", "normal", [[1, 0.3, 1.5, 2.8, 3.3]]),
           ("R2", "fronteira", [[4.0]]), ("R2", "fronteira", [[4]]),
           ("R3", "normal", [[1.2]]), ("R3", "normal", [[0.5]]), ("R3", "normal", [[3.9]]),
           ("R3", "fronteira", [[3.7, 3.3, 3.0, 2.7, 2.3, 2.0, 1.7, 1.3, 1.0, 0.7]]),
           ("R3", "fronteira", [[3.8, 3.4, 3.1, 2.8, 2.4, 2.1, 1.8, 1.4, 1.1, 0.8, 0.1]]),
           ("R3", "fronteira", [[3.99]]),
           ("R4", "fronteira", [[0.0]]), ("R4", "normal", [[0, 0.7]])],
    gerador=lambda r: ([r.choice([0, 0.0, 4.0, 4, 3.7, 3.3, 3.0, 2.7, 2.3, 2.0, 1.7, 1.3, 1.0, 0.7,
                                  round(r.uniform(0, 4), 2), r.randint(0, 4)]) for _ in range(r.randint(0, 6))],),
)
F["numerical_letter_grade"]["defeito"] = F["numerical_letter_grade"]["referencia"].replace(
    'letter_grade.append("E")', 'letter_grade.append("E+")')

# ------------------------------------------------------------------------------ check_dict_case
F["check_dict_case"] = dict(
    task="Python/95", bug_type="operator misuse", assinatura="def check_dict_case(dict) -> bool",
    titulo="Diz se todas as chaves de um dicionário são strings minúsculas ou se todas são strings maiúsculas.",
    regras={
        "R1": "Retorna `True` se o dicionário não é vazio e TODAS as chaves são strings em minúsculas "
              "(no sentido de `str.islower()`: tem ao menos uma letra e nenhuma maiúscula; ex.: `\"a1\"` conta). "
              "Os valores não importam.",
        "R2": "Retorna `True` se o dicionário não é vazio e TODAS as chaves são strings em maiúsculas "
              "(no sentido de `str.isupper()`).",
        "R3": "Se alguma chave não é string (ex.: `5`), retorna `False`.",
        "R4": "Retorna `False` se há chaves minúsculas E maiúsculas misturadas, ou se alguma chave não é "
              "nem minúscula nem maiúscula (ex.: `\"Name\"`, `\"123\"`). Todas as chaves contam, "
              "não só as primeiras.",
        "R5": "Dicionário vazio → `False`.",
    },
    fora=["Chaves com letras não ASCII."],
    resumos={"R1": "todas minúsculas", "R2": "todas maiúsculas", "R3": "chave não string",
             "R4": "mistura ou nem/nem", "R5": "vazio: False"},
    # ADAPTAÇÃO: na canonical_solution o último `else: break` encerra o laço na 2ª chave que
    # concorda com a 1ª, sem olhar as demais ({"a":1,"b":2,"C":3} dava True, contra a docstring).
    # Trocado por `continue`.
    referencia='''def check_dict_case(dict):
    if len(dict.keys()) == 0:
        return False
    else:
        state = "start"
        for key in dict.keys():

            if isinstance(key, str) == False:
                state = "mixed"
                break
            if state == "start":
                if key.isupper():
                    state = "upper"
                elif key.islower():
                    state = "lower"
                else:
                    break
            elif (state == "upper" and not key.isupper()) or (state == "lower" and not key.islower()):
                    state = "mixed"
                    break
            else:
                continue
        return state == "upper" or state == "lower"
''',
    defeito=None,
    casos=[("R1", "normal", [{"p": "pineapple", "b": "banana"}]), ("R1", "normal", [{"fruit": "Orange", "taste": "Sweet"}]),
           ("R1", "normal", [{"a1": 1, "b2": 2}]), ("R1", "fronteira", [{"a": 1}]),
           ("R2", "normal", [{"STATE": "NC", "ZIP": "12345"}]), ("R2", "fronteira", [{"A": 1}]),
           ("R2", "normal", [{"AB": 1, "C": 2, "D1": 3}]),
           ("R3", "invalida", [{"p": "pineapple", 5: "banana", "a": "apple"}]), ("R3", "invalida", [{1: "a"}]),
           ("R3", "invalida", [{"a": 1, "b": 2, 3: 3}]),
           ("R4", "normal", [{"p": "pineapple", "A": "banana", "B": "banana"}]),
           ("R4", "normal", [{"Name": "John", "Age": "36", "City": "Houston"}]),
           ("R4", "normal", [{"a": 1, "b": 2, "C": 3}]), ("R4", "normal", [{"A": 1, "B": 2, "c": 3}]),
           ("R4", "fronteira", [{"123": 1}]), ("R4", "normal", [{"a": 1, "12": 2}]),
           ("R5", "fronteira", [{}])],
    gerador=lambda r: ({k: 0 for k in r.sample(["a", "b", "zz", "AB", "C", "Q", "Name", "12", "a1", "B2", 1, 7],
                                                r.randint(0, 4))},),
)
F["check_dict_case"]["defeito"] = F["check_dict_case"]["referencia"].replace(
    'not key.isupper()) or (state', 'not key.isupper()) and (state')

# ------------------------------------------------------------------------------ closest_integer
F["closest_integer"] = dict(
    task="Python/99", bug_type="function misuse", assinatura="def closest_integer(value) -> int",
    titulo="Recebe um número escrito como string e devolve o inteiro mais próximo dele.",
    regras={
        "R1": "`value` é uma string com um número decimal (ex.: `\"10\"`, `\"15.3\"`, `\"-2.75\"`). "
              "Retorna o inteiro mais próximo desse número. Ex.: `closest_integer(\"15.3\")` → `15`.",
        "R2": "Se o número está exatamente no meio entre dois inteiros, arredonda para LONGE DO ZERO: "
              "`\"14.5\"` → `15`, `\"-14.5\"` → `-15`, `\"2.5\"` → `3`. Zeros à direita não mudam isso "
              "(`\"2.50\"` → `3`).",
        "R3": "O retorno é sempre `int` (ex.: `\"10\"` → `10`, `\"3.0\"` → `3`).",
    },
    fora=["Notação científica, string vazia, espaços, `inf`/`nan`, mais de 6 casas decimais."],
    resumos={"R1": "inteiro mais próximo", "R2": "meio: longe do zero", "R3": "retorna int"},
    referencia='''def closest_integer(value):
    from math import floor, ceil

    if value.count('.') == 1:
        # remove trailing zeros
        while (value[-1] == '0'):
            value = value[:-1]

    num = float(value)
    if value[-2:] == '.5':
        if num > 0:
            res = ceil(num)
        else:
            res = floor(num)
    elif len(value) > 0:
        res = int(round(num))
    else:
        res = 0

    return res
''',
    defeito=None,
    casos=[("R1", "normal", ["15.3"]), ("R1", "normal", ["15.7"]), ("R1", "normal", ["-15.3"]),
           ("R1", "normal", ["-2.75"]), ("R1", "normal", ["0.2"]), ("R1", "normal", ["-0.4"]),
           ("R1", "fronteira", ["7.49"]), ("R1", "fronteira", ["7.51"]),
           ("R2", "fronteira", ["14.5"]), ("R2", "fronteira", ["-15.5"]), ("R2", "fronteira", ["-14.5"]),
           ("R2", "fronteira", ["0.5"]), ("R2", "fronteira", ["-0.5"]), ("R2", "fronteira", ["2.50"]),
           ("R2", "fronteira", ["2.5"]), ("R2", "fronteira", ["4.5"]), ("R2", "fronteira", ["-3.500"]),
           ("R3", "normal", ["10"]), ("R3", "normal", ["0"]), ("R3", "normal", ["-7"]),
           ("R3", "normal", ["3.0"]), ("R3", "normal", ["100"]), ("R3", "fronteira", ["4"])],
    gerador=lambda r: (r.choice(["", "-"]) + str(r.randint(0, 30)) + r.choice(
        ["", "." + str(r.randint(0, 999)).zfill(r.randint(1, 3)), ".5", ".50", ".5" + "0" * r.randint(1, 3)]),),
)
F["closest_integer"]["defeito"] = F["closest_integer"]["referencia"].replace(
    "            res = ceil(num)\n        else:\n            res = floor(num)",
    "            res = floor(num)\n        else:\n            res = ceil(num)")

# ----------------------------------------------------------------------------------- valid_date
_VD = '''def valid_date(date):
    try:
        date = date.strip()
        month, day, year = date.split('-')
        month, day, year = int(month), int(day), int(year)
        if month < 1 or month > 12:
            return False
        if month in [1,3,5,7,8,10,12] and (day < 1 or day > 31):
            return False
        if month in [4,6,9,11] and (day < 1 or day > 30):
            return False
        if month == 2 and (day < 1 or day > 29):
            return False
    except:
        return False

    return True
'''


def _gera_data(r):
    if r.random() < 0.15:
        return (r.choice(["", "06/04/2020", "04122003", "2003-04", "01-01-2020-01", "ab-cd-efgh", "04-2003"]),)
    return (f"{r.randint(0, 14):02d}-{r.randint(0, 33):02d}-{r.randint(1900, 2100)}",)


F["valid_date"] = dict(
    task="Python/124", bug_type="variable misuse", assinatura="def valid_date(date) -> bool",
    titulo="Valida uma data escrita como string no formato mês-dia-ano (`mm-dd-yyyy`).",
    regras={
        "R1": "A string deve ter exatamente três partes separadas por `-`, na ordem MÊS-DIA-ANO, e cada parte "
              "deve ser um número inteiro. Caso contrário retorna `False` (ex.: `\"\"`, `\"06/04/2020\"`, "
              "`\"04122003\"`, `\"2003-04\"` → `False`).",
        "R2": "O mês deve estar entre 1 e 12; fora disso, `False` (ex.: `\"15-01-2012\"` → `False`).",
        "R3": "Para os meses 1, 3, 5, 7, 8, 10 e 12 o dia deve estar entre 1 e 31.",
        "R4": "Para os meses 4, 6, 9 e 11 o dia deve estar entre 1 e 30.",
        "R5": "Para o mês 2 o dia deve estar entre 1 e 29, qualquer que seja o ano "
              "(`\"02-29-2001\"` → `True`).",
        "R6": "Se todas as condições acima valem, retorna `True` (ex.: `\"03-11-2000\"` → `True`).",
    },
    fora=["Espaços ou sinais (+/-) dentro das partes; partes com largura diferente de 2-2-4 "
          "(ex.: `\"4-5-2020\"`)."],
    resumos={"R1": "formato mm-dd-yyyy", "R2": "mês 1..12", "R3": "meses de 31 dias", "R4": "meses de 30 dias",
             "R5": "fevereiro até 29", "R6": "válida: True"},
    # ADAPTAÇÃO: na canonical_solution, `month in [...] and day < 1 or day > 31` (sem parênteses)
    # torna inválido QUALQUER dia > 29 (ex.: "01-30-2020"), contra a docstring. Parênteses adicionados;
    # o defeito humano (troca dia/mês) foi aplicado sobre a versão corrigida.
    referencia=_VD,
    defeito=_VD.replace("month, day, year = date.split('-')\n        month, day, year = int(month), int(day), int(year)",
                        "day, month, year = date.split('-')\n        day, month, year = int(day), int(month), int(year)"),
    casos=[("R1", "invalida", [""]), ("R1", "invalida", ["06/04/2020"]), ("R1", "invalida", ["04122003"]),
           ("R1", "invalida", ["20030412"]), ("R1", "invalida", ["2003-04"]), ("R1", "invalida", ["04-2003"]),
           ("R1", "invalida", ["ab-cd-efgh"]), ("R1", "invalida", ["01-01-2020-01"]),
           ("R2", "invalida", ["15-01-2012"]), ("R2", "fronteira", ["00-10-2020"]), ("R2", "fronteira", ["13-01-2000"]),
           ("R2", "fronteira", ["12-31-1999"]), ("R2", "fronteira", ["01-01-2007"]), ("R2", "invalida", ["2003-04-12"]),
           ("R2", "invalida", ["21-31-2000"]),
           ("R3", "normal", ["03-11-2000"]), ("R3", "fronteira", ["01-31-2020"]), ("R3", "fronteira", ["03-32-2011"]),
           ("R3", "fronteira", ["07-00-2010"]), ("R3", "normal", ["12-30-2020"]), ("R3", "fronteira", ["08-31-2001"]),
           ("R3", "normal", ["10-01-2000"]),
           ("R4", "fronteira", ["04-30-2020"]), ("R4", "fronteira", ["04-31-3000"]), ("R4", "normal", ["06-04-2020"]),
           ("R4", "fronteira", ["04-0-2040"]), ("R4", "fronteira", ["09-31-2021"]), ("R4", "fronteira", ["11-30-2000"]),
           ("R4", "normal", ["06-06-2005"]), ("R4", "normal", ["04-12-2003"]),
           ("R5", "fronteira", ["02-29-2001"]), ("R5", "fronteira", ["02-30-2020"]), ("R5", "fronteira", ["02-00-2020"]),
           ("R5", "normal", ["02-28-2020"]), ("R5", "fronteira", ["02-01-2020"]),
           ("R3", "fronteira", ["01-32-2020"]), ("R3", "fronteira", ["05-00-2016"]), ("R3", "fronteira", ["08-32-2004"]),
           ("R3", "fronteira", ["10-00-2068"]), ("R3", "fronteira", ["12-32-2045"]),
           ("R4", "fronteira", ["06-31-2020"]), ("R4", "fronteira", ["11-01-2094"]),
           ("R6", "normal", ["05-17-1987"])],
    gerador=_gera_data,
)

# ------------------------------------------------------------------------------------ is_sorted
F["is_sorted"] = dict(
    task="Python/126", bug_type="missing logic", assinatura="def is_sorted(lst) -> bool",
    titulo="Diz se uma lista de inteiros não negativos está em ordem crescente, sem números repetidos demais.",
    regras={
        "R1": "Retorna `True` se a lista está em ordem crescente (cada elemento é maior OU IGUAL ao anterior) "
              "e `False` caso contrário. Ex.: `is_sorted([1, 3, 2, 4, 5])` → `False`.",
        "R2": "Se algum número aparece 3 ou mais vezes, retorna `False`, mesmo que a lista esteja ordenada. "
              "Aparecer 2 vezes é permitido: `is_sorted([1, 2, 2, 3, 3, 4])` → `True`, "
              "`is_sorted([1, 2, 2, 2, 3, 4])` → `False`.",
        "R3": "Lista vazia ou com um único elemento → `True`.",
    },
    fora=["Números negativos ou não inteiros."],
    resumos={"R1": "ordem não decrescente", "R2": "3+ repetições: False", "R3": "vazia/1 elemento: True"},
    referencia='''def is_sorted(lst):
    count_digit = dict([(i, 0) for i in lst])
    for i in lst:
        count_digit[i]+=1
    if any(count_digit[i] > 2 for i in lst):
        return False
    if all(lst[i-1] <= lst[i] for i in range(1, len(lst))):
        return True
    else:
        return False
''',
    defeito='''def is_sorted(lst):
    count_digit = dict([(i, 0) for i in lst])
    for i in lst:
        count_digit[i]+=1
    if all(lst[i-1] <= lst[i] for i in range(1, len(lst))):
        return True
    else:
        return False
''',
    casos=[("R1", "normal", [[1, 2, 3, 4, 5]]), ("R1", "normal", [[1, 3, 2, 4, 5]]),
           ("R1", "normal", [[1, 2, 3, 4, 5, 6, 7]]), ("R1", "normal", [[1, 3, 2, 4, 5, 6, 7]]),
           ("R1", "normal", [[3, 2, 1]]), ("R1", "normal", [[0, 5, 10]]), ("R1", "fronteira", [[2, 1]]),
           ("R1", "fronteira", [[1, 2, 4, 3]]), ("R1", "fronteira", [[1, 1]]),
           ("R2", "normal", [[1, 2, 2, 2, 3, 4]]), ("R2", "normal", [[1, 2, 3, 3, 3, 4]]),
           ("R2", "fronteira", [[1, 2, 2, 3, 3, 4]]), ("R2", "fronteira", [[5, 5, 5]]),
           ("R2", "normal", [[1, 1, 2, 2]]), ("R2", "normal", [[0, 0, 0, 1]]), ("R2", "normal", [[4, 4, 4, 4]]),
           ("R3", "fronteira", [[]]), ("R3", "fronteira", [[5]]), ("R3", "fronteira", [[0]])],
    gerador=lambda r: ((lambda l: [sorted(l) if r.random() < 0.6 else l])(
        [r.randint(0, 5) for _ in range(r.randint(0, 7))])),
)

# ------------------------------------------------------------------------------ file_name_check
F["file_name_check"] = dict(
    task="Python/141", bug_type="missing logic", assinatura="def file_name_check(file_name) -> str",
    titulo="Diz se um nome de arquivo é válido, devolvendo `'Yes'` ou `'No'`.",
    regras={
        "R1": "Retorna a string `'Yes'` se o nome é válido (todas as regras R2–R5 valem) e `'No'` caso contrário. "
              "Ex.: `file_name_check(\"example.txt\")` → `'Yes'`.",
        "R2": "O nome deve conter exatamente UM ponto `.`.",
        "R3": "A parte antes do ponto não pode ser vazia e deve começar com uma letra latina "
              "(`a`–`z` ou `A`–`Z`). Ex.: `\"1example.dll\"` → `'No'`.",
        "R4": "A parte depois do ponto deve ser exatamente `txt`, `exe` ou `dll` (em minúsculas).",
        "R5": "O nome não pode ter mais de TRÊS dígitos (`0`–`9`) no total; exatamente três é permitido.",
    },
    fora=["Letras acentuadas ou caracteres não ASCII."],
    resumos={"R1": "Yes/No", "R2": "exatamente um ponto", "R3": "começa com letra latina",
             "R4": "extensão txt/exe/dll", "R5": "no máximo 3 dígitos"},
    referencia='''def file_name_check(file_name):
    suf = ['txt', 'exe', 'dll']
    lst = file_name.split(sep='.')
    if len(lst) != 2:
        return 'No'
    if not lst[1] in suf:
        return 'No'
    if len(lst[0]) == 0:
        return 'No'
    if not lst[0][0].isalpha():
        return 'No'
    t = len([x for x in lst[0] if x.isdigit()])
    if t > 3:
        return 'No'
    return 'Yes'
''',
    defeito='''def file_name_check(file_name):
    suf = ['txt', 'exe', 'dll']
    lst = file_name.split(sep='.')
    if len(lst) != 2:
        return 'No'
    if len(lst[0]) == 0:
        return 'No'
    if not lst[0][0].isalpha():
        return 'No'
    t = len([x for x in lst[0] if x.isdigit()])
    if t > 3:
        return 'No'
    return 'Yes'
''',
    casos=[("R1", "normal", ["example.txt"]), ("R1", "normal", ["K.dll"]), ("R1", "normal", ["this_is_valid.txt"]),
           ("R1", "normal", ["no_one#knows.dll"]),
           ("R2", "invalida", ["final132"]), ("R2", "invalida", ["all.exe.txt"]), ("R2", "invalida", ["final..txt"]),
           ("R2", "invalida", ["this_is_12valid.6exe4.txt"]), ("R2", "invalida", ["a.b.exe"]),
           ("R3", "invalida", [".txt"]), ("R3", "invalida", ["1example.dll"]), ("R3", "invalida", ["_Y.txt"]),
           ("R3", "invalida", ["?aREYA.exe"]), ("R3", "invalida", ["/this_is_valid.dll"]),
           ("R3", "invalida", ["1I563_Yes3.exe"]), ("R3", "fronteira", ["z.exe"]), ("R3", "fronteira", ["Z.txt"]),
           ("R4", "invalida", ["s1sdf3.asd"]), ("R4", "invalida", ["this_is_valid.wow"]),
           ("R4", "invalida", ["this_is_valid.txtexe"]), ("R4", "invalida", ["I563_Yes3.txtt"]),
           ("R4", "invalida", ["s."]), ("R4", "invalida", ["a.TXT"]), ("R4", "invalida", ["a.ex"]),
           ("R5", "fronteira", ["MY16FILE3.exe"]), ("R5", "invalida", ["His12FILE94.exe"]),
           ("R5", "fronteira", ["I563_No.exe"]), ("R5", "normal", ["Is3youfault.txt"]),
           ("R5", "fronteira", ["a1b2c3d4.dll"]), ("R5", "fronteira", ["a123.txt"])],
    gerador=lambda r: ("".join(r.choice("aZ_1#9.") for _ in range(r.randint(0, 6)))
                       + r.choice(["", ".", "1", "12"]) + r.choice([".txt", ".exe", ".dll", ".TXT", ".ex", "txt", ""]),),
)

# ------------------------------------------------------------------------------------- simplify
F["simplify"] = dict(
    task="Python/144", bug_type="excess logic", assinatura="def simplify(x, n) -> bool",
    titulo="Diz se o produto de duas frações escritas como string é um número inteiro.",
    regras={
        "R1": "`x` e `n` são frações no formato `\"<numerador>/<denominador>\"`, com numerador e denominador "
              "inteiros positivos. Retorna `True` se o produto `x · n` é um número inteiro e `False` caso "
              "contrário. Ex.: `simplify(\"1/5\", \"5/1\")` → `True`; `simplify(\"1/6\", \"2/1\")` → `False`.",
        "R2": "As frações não precisam estar simplificadas: `\"2/4\"` vale o mesmo que `\"1/2\"` "
              "(`simplify(\"2/4\", \"4/2\")` → `True`).",
    },
    fora=["Denominador zero, números negativos, frações mal formatadas, números com mais de 6 dígitos."],
    resumos={"R1": "produto inteiro?", "R2": "frações não simplificadas"},
    referencia='''def simplify(x, n):
    a, b = x.split("/")
    c, d = n.split("/")
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
''',
    defeito='''def simplify(x, n):
    a, b = x.split("/")
    c, d = n.split("/")
    a = int(b) * int(c)
    d = int(c) * int(b)
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
''',
    casos=[("R1", "normal", ["1/5", "5/1"]), ("R1", "normal", ["1/6", "2/1"]), ("R1", "normal", ["5/1", "3/1"]),
           ("R1", "normal", ["7/10", "10/2"]), ("R1", "normal", ["7/2", "4/2"]), ("R1", "normal", ["11/6", "6/1"]),
           ("R1", "normal", ["2/3", "5/2"]), ("R1", "normal", ["5/2", "3/5"]), ("R1", "normal", ["1/5", "1/5"]),
           ("R1", "fronteira", ["1/1", "1/1"]), ("R1", "normal", ["3/4", "4/3"]), ("R1", "normal", ["1/2", "1/2"]),
           ("R1", "normal", ["3/2", "1/3"]), ("R1", "normal", ["100/7", "7/50"]), ("R1", "normal", ["10/3", "3/5"]),
           ("R2", "normal", ["2/10", "50/10"]), ("R2", "normal", ["2/4", "8/4"]), ("R2", "normal", ["2/4", "4/2"]),
           ("R2", "normal", ["6/4", "2/3"]), ("R2", "normal", ["9/6", "4/3"]), ("R2", "normal", ["4/6", "3/4"])],
    gerador=lambda r: tuple(f"{r.randint(1, 12)}/{r.randint(1, 12)}" for _ in range(2)),
)

# ------------------------------------------------------------------------------------------- bf
F["bf"] = dict(
    task="Python/148", bug_type="value misuse", assinatura="def bf(planet1, planet2) -> tuple",
    titulo="Lista os planetas cujas órbitas ficam entre as órbitas de dois planetas dados.",
    regras={
        "R1": "Os planetas, do mais próximo ao mais distante do Sol, são: `\"Mercury\"`, `\"Venus\"`, "
              "`\"Earth\"`, `\"Mars\"`, `\"Jupiter\"`, `\"Saturn\"`, `\"Uranus\"`, `\"Neptune\"` "
              "(exatamente essa grafia, com inicial maiúscula).",
        "R2": "Retorna uma TUPLA com os planetas estritamente entre `planet1` e `planet2`, ordenados do mais "
              "próximo ao mais distante do Sol, não importa qual dos dois vem primeiro. "
              "Ex.: `bf(\"Jupiter\", \"Neptune\")` → `(\"Saturn\", \"Uranus\")`; "
              "`bf(\"Earth\", \"Mercury\")` → `(\"Venus\",)`.",
        "R3": "Se os dois planetas são vizinhos ou são o mesmo planeta, retorna `()`.",
        "R4": "Se `planet1` ou `planet2` não é um dos nomes de R1 (outra grafia, minúsculas, \"Pluto\"...), "
              "retorna `()`.",
    },
    fora=["Argumentos que não são strings."],
    resumos={"R1": "nomes e ordem", "R2": "tupla dos planetas entre", "R3": "vizinhos ou iguais: ()",
             "R4": "nome inválido: ()"},
    referencia='''def bf(planet1, planet2):
    planet_names = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")
    if planet1 not in planet_names or planet2 not in planet_names or planet1 == planet2:
        return ()
    planet1_index = planet_names.index(planet1)
    planet2_index = planet_names.index(planet2)
    if planet1_index < planet2_index:
        return (planet_names[planet1_index + 1: planet2_index])
    else:
        return (planet_names[planet2_index + 1 : planet1_index])
''',
    defeito=None,
    casos=[("R1", "normal", ["Mercury", "Neptune"]), ("R1", "normal", ["Neptune", "Mercury"]),
           ("R2", "normal", ["Jupiter", "Neptune"]), ("R2", "normal", ["Earth", "Mercury"]),
           ("R2", "normal", ["Mercury", "Uranus"]), ("R2", "normal", ["Neptune", "Venus"]),
           ("R2", "fronteira", ["Venus", "Mars"]), ("R2", "fronteira", ["Mars", "Venus"]),
           ("R3", "fronteira", ["Earth", "Earth"]), ("R3", "fronteira", ["Mars", "Earth"]),
           ("R3", "fronteira", ["Earth", "Mars"]), ("R3", "fronteira", ["Uranus", "Neptune"]),
           ("R4", "invalida", ["Jupiter", "Makemake"]), ("R4", "invalida", ["Pluto", "Earth"]),
           ("R4", "invalida", ["earth", "Mars"]), ("R4", "invalida", ["", "Venus"]),
           ("R4", "invalida", ["Mercury", "Jupyter"])],
    gerador=lambda r: tuple(r.choice(PLANETAS + ("Pluto", "earth", "", "Jupyter")) for _ in range(2)),
)
F["bf"]["defeito"] = F["bf"]["referencia"].replace('"Mars", "Jupiter"', '"Mars", "Jupyter"')


# ======================================================================================= helpers
def _mesmos_tipos(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, list):
        return all(_mesmos_tipos(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return all(_mesmos_tipos(a[k], b[k]) for k in a)
    return True


def codificar(v):
    try:
        volta = json.loads(json.dumps(v))
        if volta == v and _mesmos_tipos(volta, v):
            para_codigo(v)
            return v
    except (TypeError, ValueError, PlanoInvalido):
        pass
    expr = {"$expr": repr(v)}
    para_codigo(expr)
    if para_python(expr) != v:
        raise PlanoInvalido("round-trip $expr difere")
    return expr


def carregar(codigo, nome):
    ns = {}
    exec(compile(codigo, f"<{nome}>", "exec"), ns)  # noqa: S102
    return ns[nome]


def carregar_arquivo(caminho, nome):
    s = importlib.util.spec_from_file_location("m_" + caminho.stem, caminho)
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    return getattr(mod, nome)


def mesmo(a, b):
    if isinstance(a, Exception) or isinstance(b, Exception):
        return type(a) is type(b)
    return type(a) is type(b) and a == b


def chamar(f, args):
    try:
        return f(*copy.deepcopy(list(args)))
    except Exception as e:  # noqa: BLE001
        return e


# ======================================================================================= modos
def montar():
    from nucleo.mutantes import gerar_todos
    for nome, s in F.items():
        pasta = RAIZ / "funcoes" / nome
        (pasta / "defeitos").mkdir(parents=True, exist_ok=True)
        meta = {"nome_funcao": nome, "assinatura": s["assinatura"], "excecoes": [],
                "origem": f"HumanEvalFix {s['task']} (bigcode/humanevalpack, licença MIT); bug humano: {s['bug_type']}",
                "piloto": False}
        (pasta / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        md = [f"# {nome}", "", s["titulo"], "", "## Regras", ""]
        md += [f"- **{k}** — {v}" for k, v in s["regras"].items()]
        md += ["", "## Fora do escopo", ""] + [f"- {x}" for x in s["fora"]] + [""]
        (pasta / "regras.md").write_text("\n".join(md), encoding="utf-8")
        cab = f'"""Referência: canonical_solution de HumanEvalFix {s["task"]} (licença MIT)."""\n\n\n'
        (pasta / "referencia.py").write_text(cab + s["referencia"], encoding="utf-8")
        assert s["defeito"] and s["defeito"] != s["referencia"], nome
        (pasta / "defeitos" / "d1_humanevalfix.py").write_text(
            f"# DEFEITO HUMANO (HumanEvalFix {s['task']}, bug_type: {s['bug_type']})\n" + s["defeito"], encoding="utf-8")

        ref, bug = carregar(s["referencia"], nome), carregar(s["defeito"], nome)
        casos, detecta = [], 0
        for regra, tipo, args in s["casos"]:
            esp = chamar(ref, args)
            assert not isinstance(esp, Exception), (nome, args, esp)
            casos.append({"regra": regra, "tipo": tipo,
                          "entrada": {"args": [codificar(a) for a in args], "kwargs": {}},
                          "esperado": {"retorno": codificar(esp)}})
            detecta += not mesmo(chamar(bug, args), esp)
        assert detecta, f"{nome}: nenhum caso detecta o bug humano"
        sem_caso = set(s["regras"]) - {c["regra"] for c in casos}
        assert not sem_caso, (nome, sem_caso)
        gab = {"regras": [{"id": k, "testavel": True, "resumo": v} for k, v in s["resumos"].items()], "casos": casos}
        (pasta / "gabarito.json").write_text(json.dumps(gab, ensure_ascii=False, indent=1), encoding="utf-8")
        n_m = len(gerar_todos(pasta / "referencia.py", pasta / "mutantes"))
        print(f"{nome:24} {len(casos):3} casos | bug humano detectado por {detecta} caso(s) | {n_m} mutantes")


def diferencial(nome, mutante, n):
    """Processo filho: procura uma entrada (dentro do escopo) em que o mutante difere da referência."""
    s = F[nome]
    ref = carregar(s["referencia"], nome)
    mut = carregar_arquivo(Path(mutante), nome)
    r = random.Random(7)
    for _ in range(n):
        args = s["gerador"](r)
        a, b = chamar(ref, args), chamar(mut, args)
        if not mesmo(a, b):
            print(json.dumps({"difere": True, "args": repr(args), "ref": repr(a), "mut": repr(b)}))
            return
    print(json.dumps({"difere": False}))


def equiv():
    for nome in F:
        pasta_m = RAIZ / "funcoes" / nome / "mutantes"
        arq = pasta_m / "sobreviventes_gabarito.txt"
        if not arq.exists():
            continue
        vivos = [ln.split()[0] for ln in arq.read_text(encoding="utf-8").splitlines() if ln and not ln.startswith("#")]
        for m in vivos:
            cmd = [sys.executable, "-X", "utf8", __file__, str(RAIZ), "--dif", nome, str(pasta_m / f"{m}.py"), "30000"]
            try:
                out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=60)
                res = json.loads(out.stdout.strip().splitlines()[-1]) if out.stdout.strip() else {"erro": out.stderr[-200:]}
            except subprocess.TimeoutExpired:
                res = {"difere": True, "motivo": "trava (loop infinito)"}
            cab = (pasta_m / f"{m}.py").read_text(encoding="utf-8").splitlines()[0]
            print(f"{nome:24} {m}  {cab.split('—', 1)[-1].strip()[:70]}\n      -> {res}")


if __name__ == "__main__":
    if "--dif" in sys.argv:
        i = sys.argv.index("--dif")
        diferencial(sys.argv[i + 1], sys.argv[i + 2], int(sys.argv[i + 3]))
    elif "--equiv" in sys.argv:
        equiv()
    else:
        montar()
