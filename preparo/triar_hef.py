"""Triagem do HumanEvalFix (Python) para o formato A/B.

Para cada tarefa: monta referência (declaração + solução correta) e versão com bug humano,
extrai as chamadas dos asserts do teste oficial, executa a referência para obter o esperado,
confere se todos os valores cabem no plano (JSON ou $expr permitido) e se o bug é detectado.
Uso: python -P -E triar_hef.py <parquet> <experimento> <saida.json>
"""
import ast
import copy
import json
import sys
from collections import Counter
from pathlib import Path

import pyarrow.parquet as pq

PARQUET, RAIZ, SAIDA = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(RAIZ))
from nucleo.plano import PlanoInvalido, para_codigo, para_python  # noqa: E402


def _mesmos_tipos(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, list):
        return all(_mesmos_tipos(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return all(_mesmos_tipos(a[k], b[k]) for k in a)
    return True


def codificar(v):
    """Valor Python -> valor do plano. Usa JSON puro quando o round-trip preserva tipos."""
    try:
        volta = json.loads(json.dumps(v))
        if volta == v and _mesmos_tipos(volta, v):
            para_codigo(v)
            return v
    except (TypeError, ValueError, PlanoInvalido):
        pass
    expr = {"$expr": repr(v)}
    para_codigo(expr)  # levanta PlanoInvalido se não for permitido
    if para_python(expr) != v:
        raise PlanoInvalido("round-trip $expr difere")
    return expr


def carregar(codigo, nome):
    ns = {}
    exec(compile(codigo, f"<{nome}>", "exec"), ns)  # noqa: S102 - código do dataset
    return ns


def chamadas_do_teste(teste, nome_padrao):
    arvore = ast.parse(teste)
    alvo = nome_padrao
    for fn in ast.walk(arvore):
        if isinstance(fn, ast.FunctionDef) and fn.name == "check" and fn.args.args:
            alvo = fn.args.args[0].arg
            break
    saida = []
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == alvo:
            try:
                args = [ast.literal_eval(a) for a in no.args]
                kwargs = {k.arg: ast.literal_eval(k.value) for k in no.keywords}
            except (ValueError, SyntaxError):
                return None  # entrada não literal (gerada por código) -> fora
            saida.append((args, kwargs))
    return saida


def igual(a, b):
    if isinstance(a, float) and isinstance(b, float):
        return abs(a - b) <= 1e-6 * max(1.0, abs(a))
    return type(a) is type(b) and a == b


def chamar(f, args, kwargs):
    try:
        return f(*copy.deepcopy(args), **copy.deepcopy(kwargs))
    except Exception as e:  # noqa: BLE001
        return e


def processar(r, modo):
    """modo 'ref': casos a partir da referência; modo 'bug': o bug humano é detectado?"""
    tid, ep = r["task_id"], r["entry_point"]
    info = {"bug_type": r["bug_type"], "entry_point": ep, "ok": False}
    if tid == "Python/160":  # usa eval: excluída por segurança
        info["motivo"] = "excluída: usa eval"
        return info
    cab = (r["import"] or "") + chr(10) + (r["test_setup"] or "") + chr(10)
    try:
        ref = carregar(cab + r["declaration"] + r["canonical_solution"], "ref")[ep]
        bug = carregar(cab + r["declaration"] + r["buggy_solution"], "bug")[ep]
    except Exception as e:  # noqa: BLE001
        info["motivo"] = f"não carrega: {e}"
        return info
    chamadas = chamadas_do_teste(r["test"], ep)
    if not chamadas:
        info["motivo"] = "entradas do teste não são literais"
        return info
    if modo == "bug":
        for args, kwargs in chamadas:
            esp, obtido = chamar(ref, args, kwargs), chamar(bug, args, kwargs)
            if isinstance(obtido, Exception) or not igual(obtido, esp):
                return {"bug_detectado": True}
        return {"bug_detectado": False}
    casos = []
    for args, kwargs in chamadas:
        esp = chamar(ref, args, kwargs)
        if isinstance(esp, Exception):
            info["motivo"] = f"teste espera exceção {type(esp).__name__}"
            return info
        try:
            ent = {"args": [codificar(a) for a in args], "kwargs": {k: codificar(v) for k, v in kwargs.items()}}
            casos.append({"entrada": ent, "esperado": {"retorno": codificar(esp)}})
        except PlanoInvalido as e:
            info["motivo"] = f"valor fora do plano: {str(e)[:60]}"
            return info
    info.update(ok=True, n_casos=len(casos), casos=casos, tam_docstring=len(r["docstring"]))
    return info


LINHAS = pq.read_table(PARQUET).to_pylist()
if len(sys.argv) > 5:  # processo filho: python triar_hef.py <parquet> <poc> <saida> <modo> <indice>
    print(json.dumps(processar(LINHAS[int(sys.argv[5])], sys.argv[4]), ensure_ascii=False))
    sys.exit(0)

import subprocess  # noqa: E402

def filho(i, modo, limite):
    cmd = [sys.executable, "-P", "-E", "-X", "utf8", __file__, *sys.argv[1:4], modo, str(i)]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=limite)
        return json.loads(out.stdout.strip().splitlines()[-1])
    except subprocess.TimeoutExpired:
        return None
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "motivo": f"filho falhou: {e}"}

resultado = {}
for i, r in enumerate(LINHAS):
    info = filho(i, "ref", 20) or {"ok": False, "motivo": "referência estourou o tempo"}
    info.setdefault("bug_type", r["bug_type"])
    if info.get("ok"):
        b = filho(i, "bug", 10)
        info["bug_detectado"] = True if b is None else b["bug_detectado"]
        info["bug_trava"] = b is None
    resultado[r["task_id"]] = info

SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
oks = [k for k, v in resultado.items() if v["ok"]]
print(f"{len(oks)}/{len(resultado)} tarefas cabem no formato; bug detectado pelo teste oficial em "
      f"{sum(resultado[k]['bug_detectado'] for k in oks)}")
print("motivos de exclusão:", Counter(v.get("motivo", "")[:45] for v in resultado.values() if not v["ok"]).most_common(8))
print("bug_type entre as aptas:", Counter(resultado[k]["bug_type"] for k in oks))
