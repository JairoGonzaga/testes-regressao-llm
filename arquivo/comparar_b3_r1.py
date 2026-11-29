"""Comparação rápida no ajuste2: B3 (r1) × A/B/B2 (r1 e média das 3 reps). Unidade = tarefa."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon
R = Path("poc_real")
aj = set(json.loads((R / "metades.json").read_text(encoding="utf-8"))["ajuste2"])
tt = json.loads((R / "tarefas_teste.json").read_text(encoding="utf-8"))
com_mut = {t["tarefa"] for t in tt["tabela"] if t["mutantes"] - t["equivalentes"] > 0}
L = []
for pasta in list((R / "execucoes_geral").iterdir()) + list((R / "execucoes_b3_ajuste").iterdir()):
    if not (pasta / "meta.json").exists(): continue
    m = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
    if m["funcao"] not in aj or m["status"] == "erro": continue
    r = json.loads((pasta / "resultado.json").read_text(encoding="utf-8")) if (pasta / "resultado.json").exists() else None
    u = bool(r and r["utilizavel"]); fa = r["falsos_alarmes"] if u else None
    det = (r["deteccao_defeitos"] or 0) if u else 0
    L.append(dict(t=m["funcao"], c=m["condicao"], rep=m["repeticao"], util=int(u),
                  cfa=None if fa is None else int(fa > 0), det=det,
                  ms=None if m["funcao"] not in com_mut else ((r.get("mutation_score") or 0) if u else 0),
                  suc=int(u and fa == 0 and det == 1)))
T = sorted({l["t"] for l in L if l["c"] == "B3" and l["rep"] == 1})
rng = np.random.default_rng(20261127)
def v(k, c, so_r1):
    out = []
    for t in T:
        xs = [l[k] for l in L if l["t"] == t and l["c"] == c and l[k] is not None and (not so_r1 or l["rep"] == 1)]
        out.append(np.mean(xs) if xs else np.nan)
    return np.array(out, float)
def ic(x):
    x = x[~np.isnan(x)]; b = x[rng.integers(0, len(x), (10000, len(x)))].mean(1)
    return f"{100*x.mean():5.1f}% [{100*np.percentile(b,2.5):5.1f}; {100*np.percentile(b,97.5):5.1f}] (n={len(x)})"
print(f"tarefas do ajuste2 com B3 r1: {len(T)}")
for so_r1 in (True, False):
    print("\n=== A/B/B2:", "só r1" if so_r1 else "média das 3 reps", "| B3: r1 ===")
    for k, nome in [("suc","Sucesso"),("det","Detecção"),("ms","MS (todos os mutantes)"),("cfa","Com falso alarme"),("util","Utilizável")]:
        print(f"\n{nome}")
        b3 = v(k, "B3", True)
        for c in ["A","B","B2","B3"]:
            x = v(k, c, so_r1 if c != "B3" else True)
            linha = f"  {c:3s} {ic(x)}"
            if c != "B3":
                ok = ~np.isnan(x) & ~np.isnan(b3); d = (b3 - x)[ok]
                p = wilcoxon(d).pvalue if np.any(d != 0) else 1.0
                linha += f"   B3−{c}: {100*d.mean():+5.1f} pp  melhor/igual/pior {int((d>0).sum())}/{int((d==0).sum())}/{int((d<0).sum())}  p={p:.3g}"
            print(linha)
