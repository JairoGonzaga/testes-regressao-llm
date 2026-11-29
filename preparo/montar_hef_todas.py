"""Converte AUTOMATICAMENTE as 164 tarefas do HumanEvalFix (bigcode/humanevalpack, MIT) no formato A/B.

Diferente de montar_hef.py (10 tarefas com regras escritas à mão), aqui:
  - regras.md: R1 = docstring original (inglês), sem fronteiras;
  - referencia.py: prompt (declaração + docstring + auxiliares) + canonical_solution;
  - defeitos/d1_humanevalfix.py: declaration + buggy_solution (bug humano);
  - gabarito.json: as chamadas que o teste OFICIAL (check) faz, gravadas; esperado = saída da referência;
  - mutantes: gerar_todos; os que o gabarito não mata vão para equivalentes.txt
    ("mutation score relativo ao gabarito" — não verificados à mão).

Uso: python -X utf8 montar_hef_todas.py <experimento> <parquet>            (monta todas)
     python -X utf8 montar_hef_todas.py <experimento> <parquet> --uma <i> (processo filho)
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
PARQUET = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(RAIZ))
from nucleo.plano import PlanoInvalido, para_codigo, para_python  # noqa: E402

MAX_CASOS = 60


def _mesmos_tipos(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_mesmos_tipos(x, y) for x, y in zip(a, b))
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


def mesmo(a, b):
    if isinstance(a, Exception) or isinstance(b, Exception):
        return type(a) is type(b)
    if isinstance(a, float) and isinstance(b, float):
        return abs(a - b) <= 1e-6 * max(1.0, abs(a))
    return type(a) is type(b) and a == b


def chamar(f, args, kwargs):
    try:
        return f(*copy.deepcopy(list(args)), **copy.deepcopy(kwargs))
    except Exception as e:  # noqa: BLE001
        return e


def linhas():
    import pyarrow.parquet as pq
    return pq.read_table(PARQUET).to_pylist()


def nome_pasta(r):
    return f"hef{int(r['task_id'].split('/')[1]):03d}_{r['entry_point']}"


def uma(i):
    """Processo filho: grava as chamadas do teste oficial e compara referência × bug humano."""
    r = linhas()[i]
    ep = r["entry_point"]
    fonte_ref = r["import"] + r["prompt"] + r["canonical_solution"]
    fonte_bug = r["import"] + r["declaration"] + r["buggy_solution"]
    ns_ref, ns_bug, ns_teste = {}, {}, {}
    exec(compile(fonte_ref, "<ref>", "exec"), ns_ref)  # noqa: S102
    exec(compile(fonte_bug, "<bug>", "exec"), ns_bug)  # noqa: S102
    exec(compile(fonte_ref, "<ref2>", "exec"), ns_teste)  # noqa: S102  (auxiliares para o check)
    ref, bug = ns_ref[ep], ns_bug[ep]
    gravadas = []

    def espiao(*a, **k):
        gravadas.append((copy.deepcopy(a), copy.deepcopy(k)))
        return ref(*a, **k)

    ns_teste[ep] = espiao
    exec(compile(r["test_setup"] + "\n" + r["test"], "<test>", "exec"), ns_teste)  # noqa: S102  (termina com check(ep))

    casos, vistos = [], set()
    for a, k in gravadas:
        chave = repr((a, sorted(k.items())))
        if chave in vistos:
            continue
        vistos.add(chave)
        esp = chamar(ref, a, k)
        if isinstance(esp, Exception):
            continue
        try:
            caso = {"regra": "R1", "tipo": "normal",
                    "entrada": {"args": [codificar(x) for x in a], "kwargs": {kk: codificar(v) for kk, v in k.items()}},
                    "esperado": {"retorno": codificar(esp)}}
        except (PlanoInvalido, SyntaxError, ValueError):
            continue
        casos.append((caso, not mesmo(chamar(bug, a, k), esp)))
    det = [c for c, d in casos if d]
    resto = [c for c, d in casos if not d]
    escolhidos = (det[:MAX_CASOS // 2] + resto)[:MAX_CASOS]
    print(json.dumps({"casos": escolhidos, "gravadas": len(gravadas), "unicas": len(casos), "detecta": len(det)}))


def montar():
    from nucleo.mutantes import gerar_todos
    tabela = []
    for i, r in enumerate(linhas()):
        nome = nome_pasta(r)
        ep = r["entry_point"]
        try:
            out = subprocess.run([sys.executable, "-P", "-E", "-X", "utf8", __file__, str(RAIZ), str(PARQUET), "--uma", str(i)],
                                 capture_output=True, text=True, encoding="utf-8", timeout=120)
            res = json.loads(out.stdout.strip().splitlines()[-1])
        except Exception as e:  # noqa: BLE001
            msg = (out.stderr.strip().splitlines() or [""])[-1] if "out" in locals() else ""
            tabela.append((nome, "ERRO", (repr(e) + " " + msg)[:160]))
            print(f"{nome:40} ERRO {tabela[-1][2]}")
            continue
        if not res["casos"] or not res["detecta"]:
            tabela.append((nome, "DESCARTADA", f"casos={len(res['casos'])} detecta={res['detecta']}"))
            print(f"{nome:40} DESCARTADA {tabela[-1][2]}")
            continue
        pasta = RAIZ / "funcoes" / nome
        (pasta / "defeitos").mkdir(parents=True, exist_ok=True)
        auxiliares = [d.split("(")[0].strip() for d in r["declaration"].split("def ")[1:]
                      if d.split("(")[0].strip() != ep]
        meta = {"nome_funcao": ep, "assinatura": "def " + r["signature"].strip(), "excecoes": [],
                "origem": f"HumanEvalFix {r['task_id']} (bigcode/humanevalpack, licença MIT); "
                          f"bug humano: {r['bug_type']}; conversão automática",
                "piloto": False, "auto": True}
        (pasta / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        doc = r["docstring"].strip() or r["prompt"].strip()
        md = [f"# {ep}", "", "Especificação original do HumanEval (docstring, em inglês).", "", "## Regras", "",
              "- **R1** — Comportamento descrito na docstring abaixo:", ""]
        md += ["  ```text"] + [f"  {ln}" for ln in doc.splitlines()] + ["  ```", ""]
        if auxiliares:
            md += [f"Funções auxiliares também definidas no módulo `alvo`: {', '.join(auxiliares)}.", ""]
        md += ["Código completo da declaração (sem implementação):", "", "```python", r["prompt"].rstrip(), "```", ""]
        (pasta / "regras.md").write_text("\n".join(md), encoding="utf-8")
        cab = f'"""Referência: canonical_solution de HumanEvalFix {r["task_id"]} (licença MIT)."""\n'
        (pasta / "referencia.py").write_text(cab + r["import"] + r["prompt"] + r["canonical_solution"], encoding="utf-8")
        (pasta / "defeitos" / "d1_humanevalfix.py").write_text(
            f"# DEFEITO HUMANO (HumanEvalFix {r['task_id']}, bug_type: {r['bug_type']})\n"
            + r["import"] + r["declaration"] + r["buggy_solution"], encoding="utf-8")
        gab = {"regras": [{"id": "R1", "testavel": True, "resumo": "docstring"}], "casos": res["casos"],
               "fronteiras": []}
        (pasta / "gabarito.json").write_text(json.dumps(gab, ensure_ascii=False, indent=1), encoding="utf-8")
        n_m = len(gerar_todos(pasta / "referencia.py", pasta / "mutantes"))
        tabela.append((nome, "OK", f"{len(res['casos'])} casos ({res['unicas']} únicos), "
                                   f"bug detectado por {res['detecta']}, {n_m} mutantes"))
        print(f"{nome:40} OK {tabela[-1][2]}")
    ok = sum(t[1] == "OK" for t in tabela)
    print(f"\n{ok} de {len(tabela)} convertidas")
    (RAIZ / "funcoes_hef_auto.json").write_text(json.dumps(tabela, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if "--uma" in sys.argv:
        uma(int(sys.argv[sys.argv.index("--uma") + 1]))
    else:
        montar()
