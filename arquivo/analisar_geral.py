"""Métrica geral A × B × B2 nas tarefas HEF de teste.

Uso: py -X utf8 analisar_geral.py <poc_real> <entrada> <saida>

Unidade de análise: a TAREFA (média das repetições). Execução não utilizável ou com falha do
método entra com 0 em detecção/mutation score/sucesso e fica fora de falsos alarmes.

Métrica geral (principal): SUCESSO = a suíte gerada é utilizável, passa inteira na referência
(0 falsos alarmes) e falha no código com o bug humano — o critério "fail-to-pass" do SWT-bench:
uma suíte que dá para pôr no CI e que pega o bug real.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import wilcoxon

RAIZ, ENTRADA, SAIDA = Path(sys.argv[1]), Path(sys.argv[1]) / sys.argv[2], Path(sys.argv[3])
SAIDA.mkdir(parents=True, exist_ok=True)
CONDS = ["A", "B", "B2"]
PRECO_PICO = {"entrada": 0.30, "saida": 1.20}  # US$ por 1M tokens, deepseek-flash, cache miss, pico

tt = json.loads((RAIZ / "tarefas_teste.json").read_text(encoding="utf-8"))
tarefas = tt["aprovadas"]
com_mutantes = {t["tarefa"] for t in tt["tabela"] if t["mutantes"] - t["equivalentes"] > 0}  # MS só onde há mutante não equivalente
linhas = []
for pasta in sorted(ENTRADA.iterdir()):
    if not (pasta / "meta.json").exists():
        continue
    m = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
    if m["funcao"] not in tarefas:
        continue
    r = json.loads((pasta / "resultado.json").read_text(encoding="utf-8")) if (pasta / "resultado.json").exists() else None
    util = bool(r and r["utilizavel"])
    fa = r["falsos_alarmes"] if util else None
    det = (r["deteccao_defeitos"] or 0) if util else 0
    ms = None if m["funcao"] not in com_mutantes else ((r.get("mutation_score") or 0) if util else 0)
    linhas.append({"tarefa": m["funcao"], "condicao": m["condicao"], "rep": m["repeticao"], "status": m["status"],
                   "utilizavel": int(util), "n_testes": r["n_testes"] if util else 0,
                   "falsos_alarmes": fa, "com_falso_alarme": None if fa is None else int(fa > 0),
                   "deteccao": det, "mutation_score": ms,
                   "sucesso": int(util and fa == 0 and det == 1),
                   "tokens_entrada": m.get("tokens_entrada", 0), "tokens_saida": m.get("tokens_saida", 0),
                   "chamadas": m.get("chamadas", 0)})

with open(SAIDA / "execucoes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0]))
    w.writeheader()
    w.writerows(linhas)

METRICAS = [("sucesso", "Sucesso (pega o bug, 0 falso alarme)", True),
            ("deteccao", "Detecção do bug humano", True),
            ("mutation_score", "Mutation score (relativo ao gabarito)", True),
            ("com_falso_alarme", "Execuções com falso alarme", False),
            ("utilizavel", "Execuções utilizáveis", True),
            ("n_testes", "Nº de testes", True)]

# matriz tarefa × condição (média das repetições)
presentes = sorted({l["tarefa"] for l in linhas})
completas = [t for t in presentes if all(any(l["tarefa"] == t and l["condicao"] == c for l in linhas) for c in CONDS)]


def por_tarefa(chave, cond):
    v = []
    for t in completas:
        xs = [l[chave] for l in linhas if l["tarefa"] == t and l["condicao"] == cond and l[chave] is not None]
        v.append(np.mean(xs) if xs else np.nan)
    return np.array(v, dtype=float)


rng = np.random.default_rng(20261127)


def ic_boot(x, n=10000):
    x = x[~np.isnan(x)]
    idx = rng.integers(0, len(x), (n, len(x)))
    b = x[idx].mean(axis=1)
    return x.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)


def ic_boot_dif(a, b, n=10000):
    ok = ~np.isnan(a) & ~np.isnan(b)
    d = (b - a)[ok]
    idx = rng.integers(0, len(d), (n, len(d)))
    bb = d[idx].mean(axis=1)
    return d.mean(), np.percentile(bb, 2.5), np.percentile(bb, 97.5), d


res = {"n_tarefas": len(completas), "n_execucoes": len(linhas), "metricas": {}, "comparacoes": {}}
for chave, rot, _ in METRICAS:
    res["metricas"][chave] = {c: ic_boot(por_tarefa(chave, c)) for c in CONDS}
    res["comparacoes"][chave] = {}
    for a, b in [("A", "B"), ("A", "B2"), ("B", "B2")]:
        media, lo, hi, d = ic_boot_dif(por_tarefa(chave, a), por_tarefa(chave, b))
        try:
            p = wilcoxon(d).pvalue if np.any(d != 0) else 1.0
        except ValueError:
            p = float("nan")
        res["comparacoes"][chave][f"{b}-{a}"] = {"dif": media, "lo": lo, "hi": hi, "p": p,
                                                  "melhor": int((d > 0).sum()), "igual": int((d == 0).sum()),
                                                  "pior": int((d < 0).sum())}

custo = {}
for c in CONDS:
    te = sum(l["tokens_entrada"] for l in linhas if l["condicao"] == c)
    ts = sum(l["tokens_saida"] for l in linhas if l["condicao"] == c)
    n = sum(1 for l in linhas if l["condicao"] == c)
    custo[c] = {"execucoes": n, "tokens_entrada": te, "tokens_saida": ts,
                "us_pico": te / 1e6 * PRECO_PICO["entrada"] + ts / 1e6 * PRECO_PICO["saida"],
                "chamadas_media": float(np.mean([l["chamadas"] for l in linhas if l["condicao"] == c]))}
res["custo"] = custo

# ---- resumo.md ----
def pct(x, chave):
    return f"{x:.1f}" if chave == "n_testes" else f"{100 * x:.1f}%"


def pp(x, chave):
    return f"{x:+.1f}" if chave == "n_testes" else f"{100 * x:+.1f} p.p."


md = [f"# Métrica geral — A × B × B2 (deepseek-flash, sem raciocínio)", "",
      f"{len(completas)} tarefas de teste do HumanEvalFix (nenhuma usada para ajustar B2), "
      f"{len(linhas)} execuções. Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas.", "",
      "| Métrica | A | B | B2 |", "|---|---|---|---|"]
for chave, rot, _ in METRICAS:
    cel = [f"{pct(m, chave)} [{pct(lo, chave)}–{pct(hi, chave)}]" for m, lo, hi in
           (res["metricas"][chave][c] for c in CONDS)]
    md.append(f"| {rot} | " + " | ".join(cel) + " |")
md += ["", "## Diferenças pareadas (por tarefa)", "",
       "| Métrica | Comparação | Diferença [IC 95%] | Wilcoxon p | tarefas melhor / igual / pior |", "|---|---|---|---|---|"]
for chave, rot, _ in METRICAS:
    for comp, v in res["comparacoes"][chave].items():
        md.append(f"| {rot} | {comp} | {pp(v['dif'], chave)} [{pp(v['lo'], chave)} a {pp(v['hi'], chave)}] | "
                  f"{v['p']:.3g} | {v['melhor']} / {v['igual']} / {v['pior']} |")
md += ["", "## Custo (tokens medidos × preço de pico publicado; fora do pico é metade)", "",
       "| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ (pico) |", "|---|---|---|---|---|---|"]
for c in CONDS:
    v = custo[c]
    md.append(f"| {c} | {v['execucoes']} | {v['tokens_entrada']:,} | {v['tokens_saida']:,} | "
              f"{v['chamadas_media']:.2f} | {v['us_pico']:.2f} |")
(SAIDA / "resumo.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(SAIDA / "resumo.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
print("\n".join(md))

# ---- gráficos ----
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

COR = {"A": "#2a78d6", "B": "#eb6834", "B2": "#1baf7a"}
SUP, TX1, TX2 = "#fcfcfb", "#0b0b0b", "#52514e"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": TX2, "axes.labelcolor": TX1, "xtick.color": TX2,
                     "ytick.color": TX2, "figure.facecolor": SUP, "axes.facecolor": SUP})

fig, eixos = plt.subplots(1, 5, figsize=(16, 4.2))
for ax, (chave, rot, maior) in zip(eixos, [m for m in METRICAS if m[0] != "n_testes"]):
    for i, c in enumerate(CONDS):
        m, lo, hi = res["metricas"][chave][c]
        ax.bar(i, 100 * m, width=0.62, color=COR[c], edgecolor=SUP, linewidth=2)
        ax.errorbar(i, 100 * m, yerr=[[100 * (m - lo)], [100 * (hi - m)]], color=TX1, capsize=4, lw=1.2)
        ax.text(i, 100 * hi + 2, f"{100 * m:.0f}%", ha="center", va="bottom", color=TX1, fontsize=9)
    ax.set_xticks(range(3), CONDS)
    ax.set_ylim(0, 112)
    ax.set_title(rot + ("" if maior else "\n(menor é melhor)"), fontsize=9.5, color=TX1)
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(True, color="#e4e3df", lw=0.8)
    ax.set_axisbelow(True)
fig.suptitle(f"A × B × B2 em {len(completas)} tarefas de teste do HumanEvalFix — média por tarefa, IC 95%",
             color=TX1, fontsize=11)
fig.tight_layout()
fig.savefig(SAIDA / "metricas_gerais.png", dpi=150)

fig, ax = plt.subplots(figsize=(8, 4.2))
v = res["comparacoes"]["sucesso"]
nomes = list(v)
for i, comp in enumerate(nomes):
    d = v[comp]
    ax.errorbar(100 * d["dif"], i, xerr=[[100 * (d["dif"] - d["lo"])], [100 * (d["hi"] - d["dif"])]],
                fmt="o", ms=8, color=COR[comp.split("-")[0]], capsize=5, lw=2)
    ax.text(100 * d["hi"] + 1, i, f"{100 * d['dif']:+.1f} p.p.  (p={d['p']:.2g}; {d['melhor']}↑ {d['pior']}↓)",
            va="center", color=TX1, fontsize=9)
ax.axvline(0, color=TX2, lw=1)
ax.set_yticks(range(len(nomes)), nomes)
ax.set_xlabel("Diferença na taxa de sucesso (p.p.), pareada por tarefa")
ax.spines[["top", "right"]].set_visible(False)
lim = max(abs(100 * v[c]["lo"]) for c in nomes) + 30
ax.set_xlim(-lim, lim + 10)
ax.set_title("Quem melhora a métrica geral? (IC 95% bootstrap)", color=TX1, fontsize=11)
fig.tight_layout()
fig.savefig(SAIDA / "diferencas_sucesso.png", dpi=150)
print("gráficos em", SAIDA)
