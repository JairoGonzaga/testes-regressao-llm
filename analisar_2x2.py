"""Desenho 2×2 nas tarefas HEF: informação (só especificação / vê o código) × filtro (não / sim).

        sem filtro   com filtro
  spec:      A           AF
  código:    RS          RA      (+ RC = RA com retorno de mutantes)

AF e RS saem de execuções já feitas (criar_2x2.py), sem chamada nova. RC0 (rodada 0 de RC, só nas
execuções com retorno) fica fora das condições principais e serve só para medir o retorno dentro
da mesma execução. Derivado de analisar_v6.py (mesmas métricas e estatística).

Uso: python -X utf8 analisar_2x2.py experimento <saida> <pasta1[,pasta2...]>
         [--metade teste2|ajuste2] [--modelo "claude-haiku-5-5"] [--preco 0.10,0.50]

<pastaN>: subpastas de experimento/ com as execuções (<tarefa>__<cond>__rK, com meta.json e
resultado.json). Uma mesma execução (tarefa, condição, repetição) não pode aparecer em duas pastas.

Unidade de análise: a TAREFA (média das repetições); só entram tarefas que têm todas as condições
presentes. Execução não utilizável ou que falhou entra com 0 em detecção, mutation score e sucesso
e fica fora de falsos alarmes.

SUCESSO = utilizável ∧ 0 falsos alarmes ∧ pega o bug humano (critério fail-to-pass).

ms_avaliacao: mutation score só na metade "avaliacao" dos mutantes (divisao_mutantes), a que
nenhum agente vê. É a medida justa para comparar RC (que recebe os sobreviventes da metade
"retorno") com as demais. mutation_score (todos os mutantes) fica como referência.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import wilcoxon

RAIZ, SAIDA = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
ENTRADAS = [RAIZ / p for p in sys.argv[3].split(",")]
SAIDA.mkdir(parents=True, exist_ok=True)


def opt(nome, padrao=None):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else padrao


METADE = opt("--metade")
MODELO = opt("--modelo", "claude-haiku-5-5")
PRECO = dict(zip(("entrada", "saida"), map(float, opt("--preco", "0.10,0.50").split(","))))  # US$/1M tokens
TODAS = ["A", "AF", "RS", "RA", "RC"]

sys.path.insert(0, str(RAIZ))
from nucleo import funcoes as fn  # noqa: E402
from nucleo.divisao_mutantes import dividir  # noqa: E402

tt = json.loads((RAIZ / "tarefas_teste.json").read_text(encoding="utf-8"))
tarefas = set(tt["aprovadas"])
if METADE:
    tarefas &= set(json.loads((RAIZ / "metades.json").read_text(encoding="utf-8"))[METADE])
com_mutantes = {t["tarefa"] for t in tt["tabela"] if t["mutantes"] - t["equivalentes"] > 0}

_aval = {}


def mutantes_avaliacao(tarefa):
    """Nomes dos mutantes NÃO equivalentes da metade "avaliacao"."""
    if tarefa not in _aval:
        f = fn.carregar(tarefa)
        nomes = [p.stem for p in f.mutantes]
        d = dividir(tarefa, nomes)
        _aval[tarefa] = {m for m in nomes if d[m] == "avaliacao" and m not in f.equivalentes}
    return _aval[tarefa]


linhas, vistos = [], set()
for entrada in ENTRADAS:
    for pasta in sorted(entrada.iterdir()):
        if not (pasta / "meta.json").exists():
            continue
        m = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
        if m["funcao"] not in tarefas or m["condicao"] not in TODAS + ["RC0"]:
            continue
        chave = (m["funcao"], m["condicao"], m["repeticao"])
        if chave in vistos:
            sys.exit(f"execução repetida entre pastas: {chave}")
        vistos.add(chave)
        r = json.loads((pasta / "resultado.json").read_text(encoding="utf-8")) if (pasta / "resultado.json").exists() else None
        util = bool(r and r["utilizavel"])
        fa = r["falsos_alarmes"] if util else None
        det = (r["deteccao_defeitos"] or 0) if util else 0
        ms = msa = None
        if m["funcao"] in com_mutantes:
            ms = (r.get("mutation_score") or 0) if util else 0
            aval = mutantes_avaliacao(m["funcao"])
            if aval:
                if util and r.get("mutantes"):
                    vivos = set(r["mutantes"]["sobreviventes"]) & aval
                    msa = 1 - len(vivos) / len(aval)
                else:
                    msa = 0
        linhas.append({"tarefa": m["funcao"], "condicao": m["condicao"], "rep": m["repeticao"],
                       "status": m["status"], "avaliada": int(r is not None),
                       "utilizavel": int(util), "n_testes": r["n_testes"] if util else 0,
                       "falsos_alarmes": fa, "com_falso_alarme": None if fa is None else int(fa > 0),
                       "deteccao": det, "mutation_score": ms, "ms_avaliacao": msa,
                       "sucesso": int(util and fa == 0 and det == 1),
                       "tokens_entrada": m.get("tokens_entrada", 0), "tokens_saida": m.get("tokens_saida", 0),
                       "chamadas": m.get("chamadas", 0), "rodadas": m.get("rodadas"),
                       "removidos_total": m.get("removidos_total")})

extra = [l for l in linhas if l["condicao"] == "RC0"]
linhas = [l for l in linhas if l["condicao"] != "RC0"]
if not linhas:
    sys.exit("nenhuma execução encontrada")
sem_aval = sum(1 for l in linhas if not l["avaliada"])
if sem_aval:
    print(f"AVISO: {sem_aval} execuções sem resultado.json (contam como não utilizáveis)")

CONDS = [c for c in TODAS if any(l["condicao"] == c for l in linhas)]
with open(SAIDA / "execucoes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0]))
    w.writeheader()
    w.writerows(linhas)

METRICAS = [("sucesso", "Sucesso (pega o bug, 0 falso alarme)", True),
            ("deteccao", "Detecção do bug humano", True),
            ("ms_avaliacao", "Mutation score (metade de avaliação)", True),
            ("mutation_score", "Mutation score (todos os mutantes)", True),
            ("com_falso_alarme", "Execuções com falso alarme", False),
            ("utilizavel", "Execuções utilizáveis", True),
            ("n_testes", "Nº de testes", True)]

por_t = {}
for l in linhas:
    por_t.setdefault(l["tarefa"], set()).add(l["condicao"])
completas = sorted(t for t, cs in por_t.items() if set(CONDS) <= cs)
incompletas = sorted(set(por_t) - set(completas))


def por_tarefa(chave, cond):
    v = []
    for t in completas:
        xs = [l[chave] for l in linhas if l["tarefa"] == t and l["condicao"] == cond and l[chave] is not None]
        v.append(np.mean(xs) if xs else np.nan)
    return np.array(v, dtype=float)


rng = np.random.default_rng(20261127)


def ic_boot(x, n=10000):
    x = x[~np.isnan(x)]
    if not len(x):
        return float("nan"), float("nan"), float("nan")
    b = x[rng.integers(0, len(x), (n, len(x)))].mean(axis=1)
    return x.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)


def ic_boot_dif(a, b, n=10000):
    ok = ~np.isnan(a) & ~np.isnan(b)
    d = (b - a)[ok]
    if not len(d):
        return float("nan"), float("nan"), float("nan"), d
    bb = d[rng.integers(0, len(d), (n, len(d)))].mean(axis=1)
    return d.mean(), np.percentile(bb, 2.5), np.percentile(bb, 97.5), d


# comparações: cada condição contra A; dentro das famílias: B2−B, B3−B, RC−RA
# 2×2: efeito do filtro (AF−A, RA−RS), efeito de ver o código (RS−A, RA−AF), e do retorno (RC−RA)
PARES = [p for p in [("A", "AF"), ("A", "RS"), ("RS", "RA"), ("AF", "RA"), ("RA", "RC")]
         if p[0] in CONDS and p[1] in CONDS]


def holm(ps):
    """p ajustados por Holm–Bonferroni (mesma ordem)."""
    ordem = sorted(range(len(ps)), key=lambda i: ps[i])
    aj, maxi = [0.0] * len(ps), 0.0
    for k, i in enumerate(ordem):
        maxi = max(maxi, min(1.0, (len(ps) - k) * ps[i]))
        aj[i] = maxi
    return aj


res = {"modelo": MODELO, "metade": METADE or "todas (149 aprovadas)", "n_tarefas": len(completas),
       "tarefas_incompletas": incompletas, "n_execucoes": len(linhas), "sem_resultado": sem_aval,
       "metricas": {}, "comparacoes": {}}
for chave, rot, _ in METRICAS:
    res["metricas"][chave] = {c: ic_boot(por_tarefa(chave, c)) for c in CONDS}
    comp = {}
    for a, b in PARES:
        media, lo, hi, d = ic_boot_dif(por_tarefa(chave, a), por_tarefa(chave, b))
        try:
            p = wilcoxon(d).pvalue if len(d) and np.any(d != 0) else 1.0
        except ValueError:
            p = float("nan")
        comp[f"{b}-{a}"] = {"dif": media, "lo": lo, "hi": hi, "p": p, "n": int(len(d)),
                            "melhor": int((d > 0).sum()), "igual": int((d == 0).sum()), "pior": int((d < 0).sum())}
    ps = [v["p"] if v["p"] == v["p"] else 1.0 for v in comp.values()]
    for v, pa in zip(comp.values(), holm(ps)):
        v["p_holm"] = pa
    res["comparacoes"][chave] = comp

custo = {}
for c in CONDS:
    ls = [l for l in linhas if l["condicao"] == c]
    te, ts = sum(l["tokens_entrada"] for l in ls), sum(l["tokens_saida"] for l in ls)
    custo[c] = {"execucoes": len(ls), "tokens_entrada": te, "tokens_saida": ts,
                "us": te / 1e6 * PRECO["entrada"] + ts / 1e6 * PRECO["saida"],
                "chamadas_media": float(np.mean([l["chamadas"] for l in ls]))}
res["custo"] = custo
for c in ("RA", "RC"):
    rod = [l["rodadas"] for l in linhas if l["condicao"] == c and l["rodadas"] is not None]
    if rod:
        res.setdefault("regressao", {})[c] = {"rodadas_media": float(np.mean(rod)),
                                              "dist_rodadas": {int(k): rod.count(k) for k in sorted(set(rod))}}


# ---- decomposição 2×2 (por tarefa): efeito principal de cada fator e interação ----
def ic_vetor(d, n=10000):
    d = d[~np.isnan(d)]
    if not len(d):
        return {"dif": float("nan"), "lo": float("nan"), "hi": float("nan"), "p": float("nan"), "n": 0}
    bb = d[rng.integers(0, len(d), (n, len(d)))].mean(axis=1)
    try:
        p = wilcoxon(d).pvalue if np.any(d != 0) else 1.0
    except ValueError:
        p = float("nan")
    return {"dif": float(d.mean()), "lo": float(np.percentile(bb, 2.5)), "hi": float(np.percentile(bb, 97.5)),
            "p": float(p), "n": int(len(d)), "melhor": int((d > 0).sum()), "igual": int((d == 0).sum()),
            "pior": int((d < 0).sum())}


DECOMP = [("sucesso", "Sucesso"), ("deteccao", "Detecção"), ("ms_avaliacao", "MS (metade de avaliação)"),
          ("com_falso_alarme", "Execuções com falso alarme")]
if {"A", "AF", "RS", "RA"} <= set(CONDS):
    res["decomposicao"] = {}
    for chave, rot in DECOMP:
        a, af, rs, ra = (por_tarefa(chave, c) for c in ("A", "AF", "RS", "RA"))
        res["decomposicao"][chave] = {
            "ver o código (média de RS−A e RA−AF)": ic_vetor(((rs - a) + (ra - af)) / 2),
            "filtrar (média de AF−A e RA−RS)": ic_vetor(((af - a) + (ra - rs)) / 2),
            "interação ((RA−RS) − (AF−A))": ic_vetor((ra - rs) - (af - a))}

# ---- RC: efeito do retorno só onde houve retorno (RC final × rodada 0 da MESMA execução) ----
idx0 = {(l["tarefa"], l["rep"]): l for l in extra}
pares_rc = {}
for l in linhas:
    if l["condicao"] == "RC" and (l["rodadas"] or 0) >= 1 and (l["tarefa"], l["rep"]) in idx0:
        pares_rc.setdefault(l["tarefa"], []).append((idx0[(l["tarefa"], l["rep"])], l))
if pares_rc:
    def media(vs):
        vs = [v for v in vs if v is not None]
        return np.mean(vs) if vs else np.nan
    res["rc_com_retorno"] = {"execucoes": sum(len(v) for v in pares_rc.values()), "tarefas": len(pares_rc),
                             "metricas": {}}
    for chave, rot in DECOMP + [("n_testes", "Nº de testes")]:
        r0 = np.array([media([p[0][chave] for p in v]) for v in pares_rc.values()], dtype=float)
        rf = np.array([media([p[1][chave] for p in v]) for v in pares_rc.values()], dtype=float)
        res["rc_com_retorno"]["metricas"][chave] = {"rodada0": float(np.nanmean(r0)), "final": float(np.nanmean(rf)),
                                                    **ic_vetor(rf - r0)}


# ---- resumo.md ----
def pct(x, chave):
    if x != x:
        return "—"
    return f"{x:.1f}" if chave == "n_testes" else f"{100 * x:.1f}%"


def pp(x, chave):
    if x != x:
        return "—"
    return f"{x:+.1f}" if chave == "n_testes" else f"{100 * x:+.1f} p.p."


titulo_metade = f", metade {METADE}" if METADE else ""
md = [f"# Desenho 2×2 — {' × '.join(CONDS)} ({MODELO}{titulo_metade})", "",
      f"{len(completas)} tarefas do HumanEvalFix com todas as condições, {len(linhas)} execuções. "
      "Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas (semente 20261127).", ""]
if incompletas:
    md += [f"Fora da análise por faltar alguma condição: {', '.join(incompletas)}.", ""]
if sem_aval:
    md += [f"**{sem_aval} execuções sem resultado.json** (contadas como não utilizáveis).", ""]
md += ["| Métrica | " + " | ".join(CONDS) + " |", "|---" * (len(CONDS) + 1) + "|"]
for chave, rot, _ in METRICAS:
    cel = [f"{pct(m, chave)} [{pct(lo, chave)}–{pct(hi, chave)}]" for m, lo, hi in
           (res["metricas"][chave][c] for c in CONDS)]
    md.append(f"| {rot} | " + " | ".join(cel) + " |")
md += ["", "## Diferenças pareadas (por tarefa)", "",
       "p de Wilcoxon (pares com diferença zero descartados); p Holm ajusta dentro de cada métrica "
       f"pelas {len(PARES)} comparações.", "",
       "| Métrica | Comparação | Diferença [IC 95%] | p | p Holm | tarefas melhor / igual / pior |",
       "|---|---|---|---|---|---|"]
for chave, rot, _ in METRICAS:
    for comp, v in res["comparacoes"][chave].items():
        md.append(f"| {rot} | {comp} | {pp(v['dif'], chave)} [{pp(v['lo'], chave)} a {pp(v['hi'], chave)}] | "
                  f"{v['p']:.3g} | {v['p_holm']:.3g} | {v['melhor']} / {v['igual']} / {v['pior']} |")
md += ["", f"## Custo (tokens medidos × US$ {PRECO['entrada']:.2f} / {PRECO['saida']:.2f} por 1M de entrada / saída)", "",
       "| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ |", "|---|---|---|---|---|---|"]
for c in CONDS:
    v = custo[c]
    md.append(f"| {c} | {v['execucoes']} | {v['tokens_entrada']:,} | {v['tokens_saida']:,} | "
              f"{v['chamadas_media']:.2f} | {v['us']:.3f} |")
md.append(f"| **Total** | {sum(v['execucoes'] for v in custo.values())} | "
          f"{sum(v['tokens_entrada'] for v in custo.values()):,} | {sum(v['tokens_saida'] for v in custo.values()):,} | | "
          f"{sum(v['us'] for v in custo.values()):.3f} |")
if "regressao" in res:
    md += ["", "## Rodadas de regressão", ""]
    for c, v in res["regressao"].items():
        md.append(f"- {c}: média {v['rodadas_media']:.2f} rodadas; distribuição {v['dist_rodadas']}")
if "decomposicao" in res:
    md += ["", "## Decomposição 2×2 (por tarefa)", "",
           "Efeito principal = média das duas diferenças simples; interação = quanto o filtro vale a mais "
           "(ou a menos) quando o modelo vê o código. p de Wilcoxon, sem ajuste.", "",
           "| Métrica | Efeito | Diferença [IC 95%] | p | tarefas melhor / igual / pior |", "|---|---|---|---|---|"]
    for chave, rot in DECOMP:
        for ef, v in res["decomposicao"][chave].items():
            md.append(f"| {rot} | {ef} | {pp(v['dif'], chave)} [{pp(v['lo'], chave)} a {pp(v['hi'], chave)}] | "
                      f"{v['p']:.3g} | {v.get('melhor', 0)} / {v.get('igual', 0)} / {v.get('pior', 0)} |")
if "rc_com_retorno" in res:
    v0 = res["rc_com_retorno"]
    md += ["", f"## RC só onde houve retorno ({v0['execucoes']} execuções em {v0['tarefas']} tarefas)", "",
           "Compara, na MESMA execução, a suíte da rodada 0 (já filtrada, igual a uma RA) com a final. "
           "Média por tarefa; p de Wilcoxon.", "",
           "| Métrica | Rodada 0 | Final | Diferença [IC 95%] | p | tarefas melhor / igual / pior |",
           "|---|---|---|---|---|---|"]
    for chave, rot in DECOMP + [("n_testes", "Nº de testes")]:
        v = v0["metricas"][chave]
        md.append(f"| {rot} | {pct(v['rodada0'], chave)} | {pct(v['final'], chave)} | {pp(v['dif'], chave)} "
                  f"[{pp(v['lo'], chave)} a {pp(v['hi'], chave)}] | {v['p']:.3g} | "
                  f"{v.get('melhor', 0)} / {v.get('igual', 0)} / {v.get('pior', 0)} |")
(SAIDA / "resumo.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(SAIDA / "resumo.json").write_text(json.dumps(res, indent=1, default=float, ensure_ascii=False), encoding="utf-8")
print("\n".join(md))

# ---- gráficos (PNG; rótulos de valor em cada barra e tabela em resumo.md como alternativa à cor) ----
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# paleta categórica em ordem fixa (validada: validate_palette.js --mode light, todas PASS)
COR = dict(zip(TODAS, ["#2a78d6", "#e34948", "#6250d6", "#e87ba4", "#008300"]))
SUP, TX1, TX2, GRADE = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": TX2, "axes.labelcolor": TX1, "xtick.color": TX2,
                     "ytick.color": TX2, "figure.facecolor": SUP, "axes.facecolor": SUP})

graf = [m for m in METRICAS if m[0] not in ("n_testes", "mutation_score")]
fig, eixos = plt.subplots(1, len(graf), figsize=(3.4 * len(graf), 4.4))
for ax, (chave, rot, maior) in zip(eixos, graf):
    for i, c in enumerate(CONDS):
        m, lo, hi = res["metricas"][chave][c]
        if m != m:
            continue
        ax.bar(i, 100 * m, width=0.7, color=COR[c], edgecolor=SUP, linewidth=2)
        ax.errorbar(i, 100 * m, yerr=[[100 * (m - lo)], [100 * (hi - m)]], color=TX1, capsize=3, lw=1)
        ax.text(i, 100 * hi + 2, f"{100 * m:.0f}", ha="center", va="bottom", color=TX1, fontsize=8)
    ax.set_xticks(range(len(CONDS)), CONDS)
    ax.set_ylim(0, 112)
    ax.set_title(rot + (" (%)" if maior else " (%)\n(menor é melhor)"), fontsize=9.5, color=TX1)
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(True, color=GRADE, lw=0.8)
    ax.set_axisbelow(True)
fig.suptitle(f"{' × '.join(CONDS)} em {len(completas)} tarefas do HumanEvalFix{titulo_metade} — "
             f"{MODELO}; média por tarefa, IC 95%", color=TX1, fontsize=11)
fig.tight_layout()
fig.savefig(SAIDA / "metricas_gerais.png", dpi=150)

for chave, arq, rotx in [("sucesso", "diferencas_sucesso.png", "Diferença na taxa de sucesso (p.p.)"),
                         ("ms_avaliacao", "diferencas_ms_avaliacao.png", "Diferença no mutation score, metade de avaliação (p.p.)")]:
    v = res["comparacoes"][chave]
    nomes = list(v)[::-1]
    fig, ax = plt.subplots(figsize=(9, 0.55 * len(nomes) + 1.6))
    for i, comp in enumerate(nomes):
        d = v[comp]
        if d["dif"] != d["dif"]:
            continue
        ax.errorbar(100 * d["dif"], i, xerr=[[100 * (d["dif"] - d["lo"])], [100 * (d["hi"] - d["dif"])]],
                    fmt="o", ms=8, color=COR[comp.split("-")[0]], capsize=4, lw=2)
        ax.text(100 * d["hi"] + 1.5, i, f"{100 * d['dif']:+.1f}  (p Holm={d['p_holm']:.2g}; "
                f"{d['melhor']}↑ {d['pior']}↓)", va="center", color=TX1, fontsize=8.5)
    ax.axvline(0, color=TX2, lw=1)
    ax.set_yticks(range(len(nomes)), [n.replace("-", " − ") for n in nomes])
    ax.set_xlabel(rotx + ", pareada por tarefa")
    ax.spines[["top", "right"]].set_visible(False)
    ax.xaxis.grid(True, color=GRADE, lw=0.8)
    ax.set_axisbelow(True)
    lims = [abs(100 * v[c]["lo"]) for c in nomes if v[c]["lo"] == v[c]["lo"]] + \
           [abs(100 * v[c]["hi"]) for c in nomes if v[c]["hi"] == v[c]["hi"]]
    lim = (max(lims) if lims else 10) + 5
    ax.set_xlim(-lim, lim + 30)
    ax.set_title(f"Quem melhora? IC 95% bootstrap — {MODELO}{titulo_metade}", color=TX1, fontsize=11)
    fig.tight_layout()
    fig.savefig(SAIDA / arq, dpi=150)

# custo × sucesso
fig, ax = plt.subplots(figsize=(7, 4.4))
for c in CONDS:
    m, lo, hi = res["metricas"]["sucesso"][c]
    x = custo[c]["us"] / max(custo[c]["execucoes"], 1) * 1000
    ax.errorbar(x, 100 * m, yerr=[[100 * (m - lo)], [100 * (hi - m)]], fmt="o", ms=9, color=COR[c], capsize=3, lw=1.2)
    ax.annotate(c, (x, 100 * m), xytext=(7, 4), textcoords="offset points", color=TX1, fontsize=9)
ax.set_xlabel("Custo médio por execução (US$ por mil execuções)")
ax.set_ylabel("Sucesso (%)")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(True, color=GRADE, lw=0.8)
ax.set_axisbelow(True)
ax.set_title(f"Custo × sucesso — {MODELO}{titulo_metade}", color=TX1, fontsize=11)
fig.tight_layout()
fig.savefig(SAIDA / "custo_sucesso.png", dpi=150)
print("gráficos em", SAIDA)
