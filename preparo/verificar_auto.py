"""Valida as tarefas HEF convertidas automaticamente que NÃO foram usadas no ajuste e grava
equivalentes.txt = mutantes que o gabarito não mata ("mutation score relativo ao gabarito").

Uso: python -X utf8 verificar_auto.py <experimento>
Saída: <experimento>/tarefas_teste.json  (lista das tarefas aprovadas: gabarito passa na referência
       e detecta o bug humano) e um resumo por tarefa.
"""
import io
import json
import sys
from contextlib import redirect_stdout
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RAIZ))
import os  # noqa: E402
os.chdir(RAIZ)
from nucleo import funcoes as fn  # noqa: E402
from verificar_gabarito import verificar  # noqa: E402

AJUSTE = {68, 78, 81, 95, 99, 124, 126, 141, 144, 148}

pastas = sorted(p.name for p in (RAIZ / "funcoes").glob("hef*") if int(p.name[3:6]) not in AJUSTE)
aprovadas, tabela = [], []
for nome in pastas:
    f = fn.listar(nomes=[nome])[0]
    eq = f.pasta_mutantes / "equivalentes.txt"
    if eq.exists():
        eq.unlink()  # recalcula do zero
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            ok = verificar(f)
    except Exception as e:  # noqa: BLE001
        ok = False
        buf.write(f"EXCECAO {e!r}")
    texto = buf.getvalue()
    ref_ok = "passam na referência" in texto
    det_ok = "defeitos detectados pelo gabarito" in texto and "NÃO detectados" not in texto
    sob = f.pasta_mutantes / "sobreviventes_gabarito.txt"
    nomes_sob = []
    if sob.exists():
        nomes_sob = [ln.split()[0] for ln in sob.read_text(encoding="utf-8").splitlines()
                     if ln.strip() and not ln.startswith("#")]
    eq.write_text("# AUTOMÁTICO: mutantes que o gabarito (teste oficial do HumanEvalFix) não mata.\n"
                  "# Não inspecionados à mão — o mutation score destas tarefas é RELATIVO AO GABARITO.\n"
                  + "".join(n + "\n" for n in nomes_sob), encoding="utf-8")
    n_mut = len(f.mutantes)
    aprovada = ref_ok and det_ok and n_mut - len(nomes_sob) > 0
    tabela.append({"tarefa": nome, "ref_ok": ref_ok, "defeito_detectado": det_ok, "mutantes": n_mut,
                   "equivalentes": len(nomes_sob), "aprovada": aprovada})
    if aprovada:
        aprovadas.append(nome)
    print(f"{nome:40} ref={'ok' if ref_ok else 'FALHA'} defeito={'ok' if det_ok else 'FALHA'} "
          f"mut={n_mut} eq={len(nomes_sob)} {'APROVADA' if aprovada else 'EXCLUIDA'}", flush=True)

(RAIZ / "tarefas_teste.json").write_text(json.dumps({"aprovadas": aprovadas, "tabela": tabela},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
print(f"\n{len(aprovadas)} de {len(pastas)} tarefas de teste aprovadas")
