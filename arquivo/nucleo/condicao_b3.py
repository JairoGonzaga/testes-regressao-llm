"""Condição B3 — oráculo verificado por execução (versão 3 do agente).

Declarada DEPOIS do diagnóstico dos falsos alarmes de B/B2 na metade "ajuste2" das tarefas
HEF de teste (poc_real/metades.json). Deve ser avaliada só na metade "teste2".

Diagnóstico que motivou B3 (falsos alarmes de B no ajuste2, 120 testes):
  - valor esperado calculado "de cabeça" errado em entradas grandes (sum_squares, fib4...);
  - tipo errado (lista no lugar de tupla: 33 testes numa só tarefa);
  - leitura ambígua da regra (intersection, find_zero);
  - entradas fora do contrato que fazem a função quebrar.

O que B3 muda (os arquivos congelados não mudam; B3 só reaproveita validação e conversão):
  1. O modelo propõe SÓ ENTRADAS (pequenas, dentro do domínio das regras) — nunca valores.
  2. Em conversas separadas, o modelo escreve N_IMPL implementações independentes da função,
     só a partir das regras (o agente continua sem ver o código real).
  3. O agente EXECUTA as implementações em cada entrada. O valor esperado é o que elas
     devolvem — só quando todas concordam no valor e no tipo. Discordância → caso descartado.
  4. Exceção esperada só entra se todas lançam a mesma E ela aparece nas regras (ou é uma
     exceção própria da função). Se todas quebram numa entrada "normal" → entrada fora do
     contrato → descartada.
O agente nunca roda nada contra a referência.
"""

import builtins
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from . import prompts
from .condicoes import checar_coleta, extrair_codigo
from .plano import FUNCOES_PERMITIDAS, PlanoInvalido, extrair_json, para_codigo, validar_expr, validar_plano

N_IMPL = 2                     # implementações sempre pedidas
N_DESEMPATE = 1                # mais uma, só se as N_IMPL discordarem em algum caso
MAX_CHAMADAS_B3 = 8            # 1 plano (+1 reparo) + 3 implementações (+ novas tentativas)
TOL = 1e-6                     # tolerância para float (métodos numéricos diferentes)
TEMPO_IMPL_S = 30              # tempo máximo para rodar uma implementação em todas as entradas
CASOS_ALVO = "20 a 30"


def prompt_entradas(funcao) -> str:
    return prompts.contexto_comum(funcao) + f"""

## Formato da resposta (versão 3: você escolhe SÓ as entradas)
Os valores esperados serão calculados depois, por execução; aqui você escolhe apenas as
ENTRADAS dos casos de teste. Responda APENAS com um objeto JSON:

{{"casos": [
  {{"id": "C1", "regra": "R1", "tipo": "normal", "descricao": "o que o caso exercita",
   "entrada": {{"args": [ ... ], "kwargs": {{ ... }}}}}}
]}}

- Proponha {CASOS_ALVO} casos, cobrindo todas as regras, os valores-limite (dos dois lados de
  cada limite) e as entradas inválidas que as regras definem.
- Use entradas PEQUENAS e simples (números pequenos, listas e strings curtas): um caso deve
  rodar em milissegundos e seu resultado deve ser fácil de conferir.
- Fique DENTRO do domínio que as regras/assinatura descrevem. Só use entrada fora do domínio
  se as regras disserem o que acontece com ela.
- "tipo" é "normal", "fronteira" ou "invalida".
- "args" e "kwargs" usam valores JSON. Para tuplas, sets, inf etc. use
  {{"$expr": "<expressão Python>"}} (só literais, aritmética e float, int, str, bytes, list,
  tuple, set, dict, bool)."""


def prompt_implementacao(funcao, k: int) -> str:
    excecoes = ""
    if funcao.excecoes:
        excecoes = (f"\nAs exceções {', '.join(funcao.excecoes)} JÁ ESTÃO DEFINIDAS no módulo "
                    "(não as redefina nem importe).")
    estilo = ("Escreva a implementação mais direta e legível que siga as regras à risca."
              if k == 0 else
              "Escreva a implementação de um jeito DIFERENTE do óbvio (outra estratégia ou outra "
              "decomposição), conferindo cada regra com cuidado, inclusive tipos de retorno e casos-limite."
              if k == 1 else
              "Antes de escrever o código, resolva à mão 2 ou 3 exemplos pequenos seguindo as regras "
              "(em comentários), depois implemente e confira que o código reproduz esses exemplos.")
    return f"""Implemente a função descrita abaixo em Python, seguindo APENAS as regras de negócio.

## Assinatura
```python
{funcao.assinatura}
```{excecoes}

## Regras de negócio
{funcao.regras_md.strip()}

## Instruções
- {estilo}
- Respeite exatamente o tipo de retorno que as regras indicam (por exemplo, tupla × lista).
- Use só a biblioteca padrão. Não leia arquivos, não use rede, não imprima nada.
- Responda com UM bloco ```python ... ``` contendo a função `{funcao.nome_funcao}` (e
  funções auxiliares, se precisar)."""


# ---------------------------------------------------------------------------------
# Execução das implementações (subprocesso isolado, com tempo limite)
# ---------------------------------------------------------------------------------
_EXECUTOR = r'''
import builtins, json, sys, importlib.util
spec = importlib.util.spec_from_file_location("impl", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
f = getattr(mod, sys.argv[2])
casos = json.load(open(sys.argv[3], encoding="utf-8"))
amb = {"__builtins__": {n: getattr(builtins, n) for n in
       ("float", "int", "str", "bytes", "list", "tuple", "set", "dict", "frozenset", "bool", "complex")}}
saida = {}
for cid, args_c, kwargs_c in casos:
    try:
        args = [eval(a, amb) for a in args_c]
        kwargs = {k: eval(v, amb) for k, v in kwargs_c.items()}
        r = f(*args, **kwargs)
        saida[cid] = {"repr": repr(r)[:20000], "tipo": type(r).__name__}
    except BaseException as e:
        saida[cid] = {"excecao": type(e).__name__}
sys.stdout.write("\n" + json.dumps(saida) + "\n")
'''


def _executar(tmp: Path, funcao, arquivo_casos: str, timeout: float):
    try:
        r = subprocess.run([sys.executable, "-I", str(tmp / "exec.py"), str(tmp / "impl.py"),
                            funcao.nome_funcao, str(tmp / arquivo_casos)],
                           cwd=tmp, capture_output=True, text=True, timeout=timeout, encoding="utf-8")
    except subprocess.TimeoutExpired:
        return "tempo"
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        return None


def _rodar_impl(codigo: str, funcao, casos_cod) -> dict | None:
    """Roda a implementação em todos os casos; devolve {id: resultado} ou None se não carregar."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        prefixo = "".join(f"class {e}(Exception):\n    pass\n\n" for e in funcao.excecoes)
        (tmp / "impl.py").write_text(prefixo + codigo, encoding="utf-8")
        (tmp / "exec.py").write_text(_EXECUTOR, encoding="utf-8")
        (tmp / "casos.json").write_text(json.dumps(casos_cod), encoding="utf-8")
        r = _executar(tmp, funcao, "casos.json", TEMPO_IMPL_S)
        if r != "tempo":
            return r
        res = {}
        for c in casos_cod:  # um a um, para isolar a entrada lenta
            (tmp / "um.json").write_text(json.dumps([c]), encoding="utf-8")
            p = _executar(tmp, funcao, "um.json", 5)
            if p is None:
                return None
            res.update({c[0]: {"tempo": True}} if p == "tempo" else p)
        return res


# ---------------------------------------------------------------------------------
# Consenso e template
# ---------------------------------------------------------------------------------
_AMB = {"__builtins__": {n: getattr(builtins, n) for n in FUNCOES_PERMITIDAS}}


def _valor(rep: str):
    """repr → (valor, código), só se o repr for uma expressão permitida (literais e afins)."""
    especiais = {"nan": "float('nan')", "inf": "float('inf')", "-inf": "-float('inf')"}
    codigo = especiais.get(rep, rep)
    validar_expr(codigo)
    return eval(codigo, _AMB), codigo


def _iguais(a, b) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, float):
        return (math.isnan(a) and math.isnan(b)) or math.isclose(a, b, rel_tol=TOL, abs_tol=TOL)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_iguais(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(_iguais(a[k], b[k]) for k in a)
    return a == b


def _float_aninhado(v) -> bool:
    if isinstance(v, (list, tuple, set, frozenset)):
        return any(isinstance(x, float) or _float_aninhado(x) for x in v)
    if isinstance(v, dict):
        return any(isinstance(x, float) or _float_aninhado(x) for x in v.values())
    return False


def _lista_plana_de_numeros(v) -> bool:
    return isinstance(v, (list, tuple)) and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v)


def _excecao_prevista(nome: str, funcao) -> bool:
    return nome in funcao.excecoes or re.search(rf"\b{re.escape(nome)}\b", funcao.regras_md) is not None


def _classes(rs):
    """Agrupa os resultados de um caso em classes equivalentes: [(representante, n_apoios)]."""
    classes = []
    for r in rs:
        if "excecao" in r:
            chave = ("excecao", r["excecao"])
        else:
            try:
                chave = ("valor",) + _valor(r["repr"])
            except (PlanoInvalido, SyntaxError, ValueError, TypeError, NameError, MemoryError):
                chave = ("irrepresentavel", r.get("repr"))
        for i, (c, n) in enumerate(classes):
            if c[0] == chave[0] and (c[1] == chave[1] if c[0] != "valor" else _iguais(c[1], chave[1])):
                classes[i] = (c, n + 1)
                break
        else:
            classes.append((chave, 1))
    return sorted(classes, key=lambda x: -x[1])


def precisa_desempate(casos, resultados) -> bool:
    return any(len(_classes([r[c["id"]] for r in resultados if c["id"] in r and not r[c["id"]].get("tempo")])) > 1
               for c in casos)


def consenso(casos, resultados, funcao):
    """Devolve (casos_com_esperado, contagem_de_descartes_por_motivo).

    Com 2 implementações exige unanimidade; com 3, maioria (2 de 3)."""
    finais, descartes = [], {}
    quorum = len(resultados) if len(resultados) < 3 else len(resultados) // 2 + 1

    def descarta(motivo):
        descartes[motivo] = descartes.get(motivo, 0) + 1

    for c in casos:
        rs = [r.get(c["id"]) for r in resultados]
        rs = [r for r in rs if r is not None and not r.get("tempo")]
        if len(rs) < quorum:
            descarta("tempo ou sem resultado")
            continue
        (chave, n), *_ = _classes(rs)
        if n < quorum:
            descarta("discordam")
            continue
        if chave[0] == "irrepresentavel":
            descarta("valor não representável")
            continue
        if chave[0] == "excecao":
            if _excecao_prevista(chave[1], funcao):
                finais.append(dict(c, esperado={"excecao": chave[1]}))
            else:
                descarta("quebram (fora do contrato)")
            continue
        _, v, codigo = chave
        if _float_aninhado(v) and not _lista_plana_de_numeros(v):
            descarta("float aninhado")
            continue
        finais.append(dict(c, esperado={"retorno_codigo": codigo, "retorno_tipo": type(v).__name__,
                                        "aprox": isinstance(v, float) or _float_aninhado(v)}))
    return finais, descartes


def renderizar_b3(casos, funcao) -> str:
    linhas = [f'"""Testes gerados pela condição B3 (oráculo verificado por execução) para {funcao.nome}."""',
              "", "import math", "", "import pytest", "", funcao.linha_importacao, "", ""]
    usados = set()
    for c in casos:
        args = [para_codigo(a) for a in c["entrada"].get("args", [])]
        kwargs = [f"{k}={para_codigo(v)}" for k, v in (c["entrada"].get("kwargs") or {}).items()]
        chamada = f"{funcao.nome_funcao}({', '.join(args + kwargs)})"
        base = re.sub(r"\W+", "_", f"test_{c['id']}_{c['regra']}".lower()).strip("_")
        nome, k = base, 2
        while nome in usados:
            nome, k = f"{base}_{k}", k + 1
        usados.add(nome)
        desc = " ".join(str(c.get("descricao", "")).split())[:200]
        linhas.append(f"def {nome}():")
        linhas.append(f"    # [{c['regra']}/{c.get('tipo', 'normal')}] {desc}".rstrip())
        e = c["esperado"]
        if "excecao" in e:
            linhas += [f"    with pytest.raises({e['excecao']}):", f"        {chamada}"]
        elif e["retorno_codigo"] == "float('nan')":
            linhas.append(f"    assert math.isnan({chamada})")
        else:
            comparar = f"pytest.approx({e['retorno_codigo']}, rel={TOL}, abs={TOL})" if e["aprox"] else e["retorno_codigo"]
            linhas += [f"    r = {chamada}", f"    assert type(r).__name__ == {e['retorno_tipo']!r}",
                       f"    assert r == {comparar}"]
        linhas += ["", ""]
    return "\n".join(linhas).rstrip() + "\n"


# ---------------------------------------------------------------------------------
# A condição
# ---------------------------------------------------------------------------------
def _plano_entradas(funcao, cliente, contexto, reg, log):
    mensagens = [{"role": "user", "content": prompt_entradas(funcao)}]
    melhor = []
    for _ in range(2):
        resp = reg.chamar(cliente, mensagens, contexto)
        mensagens.append({"role": "assistant", "content": resp.texto})
        try:
            dados = extrair_json(resp.texto)
            if isinstance(dados, list):
                dados = {"casos": dados}
            for c in (dados.get("casos") or []) if isinstance(dados, dict) else []:
                if isinstance(c, dict):
                    c["esperado"] = {"retorno": None}  # só para reaproveitar a validação de B
            validos, erros = validar_plano(dados, funcao)
        except PlanoInvalido as e:
            validos, erros = [], [str(e)]
        log.append({"chamada": reg.chamadas, "etapa": "entradas", "validos": len(validos), "erros": erros[:20]})
        if len(validos) > len(melhor):
            melhor = validos
        if not erros:
            break
        mensagens.append({"role": "user", "content": prompts.prompt_reparo_plano(erros)})
    vistos, unicos = set(), []
    for c in melhor:
        chave = json.dumps(c["entrada"], sort_keys=True, ensure_ascii=False)
        if chave not in vistos:
            vistos.add(chave)
            unicos.append(c)
    return unicos


def condicao_b3(funcao, cliente, pasta: Path, contexto: dict, reg) -> dict:
    log = []

    def gravar_log():
        (pasta / "validacao_plano.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")

    casos = _plano_entradas(funcao, cliente, contexto, reg, log)
    if not casos:
        gravar_log()
        return {"status": "falha", "erro": "nenhuma entrada válida"}
    casos_cod = [[c["id"], [para_codigo(a) for a in c["entrada"].get("args", [])],
                  {k: para_codigo(v) for k, v in (c["entrada"].get("kwargs") or {}).items()}] for c in casos]

    resultados = []

    def pedir(k):
        for tentativa in range(2):
            if reg.chamadas >= MAX_CHAMADAS_B3:
                break
            resp = reg.chamar(cliente, [{"role": "user", "content": prompt_implementacao(funcao, k)}], contexto)
            codigo = extrair_codigo(resp.texto)
            r = _rodar_impl(codigo, funcao, casos_cod)
            log.append({"chamada": reg.chamadas, "etapa": f"implementacao_{k + 1}", "tentativa": tentativa + 1,
                        "carregou": r is not None})
            if r is not None:
                resultados.append(r)
                (pasta / f"impl_{k + 1}.py").write_text(codigo, encoding="utf-8")
                return

    for k in range(N_IMPL):
        pedir(k)
    desempate = len(resultados) == N_IMPL and precisa_desempate(casos, resultados)
    if desempate:
        for k in range(N_IMPL, N_IMPL + N_DESEMPATE):
            pedir(k)

    if not resultados:
        gravar_log()
        return {"status": "falha", "erro": "nenhuma implementação executável"}
    finais, descartes = consenso(casos, resultados, funcao)
    log.append({"etapa": "consenso", "implementacoes": len(resultados), "desempate": desempate, "entradas": len(casos),
                "mantidos": len(finais), "descartes": descartes})
    gravar_log()
    (pasta / "plano.json").write_text(json.dumps({"casos": finais}, ensure_ascii=False, indent=1), encoding="utf-8")
    if not finais:
        return {"status": "falha", "erro": "nenhum caso com consenso", "implementacoes": len(resultados)}
    codigo = renderizar_b3(finais, funcao)
    erro = checar_coleta(funcao, codigo)
    if erro:
        return {"status": "falha", "erro": f"coleta: {erro[-300:]}"}
    (pasta / "test_gerado.py").write_text(codigo, encoding="utf-8")
    return {"status": "ok", "casos_plano": len(finais), "entradas": len(casos), "implementacoes": len(resultados),
            "desempate": desempate, "descartes": descartes}
