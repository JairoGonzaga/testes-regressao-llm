"""Monta as condições AF e RS do desenho 2×2 a partir de execuções já feitas, SEM chamar a API.

  AF (A + filtro): o test_gerado.py de A passa pelo mesmo filtro de RA (roda na referência e
      remove os testes que falham) — informação de A, filtro de RA.
  RS (RA sem filtro): o código cru da 1ª resposta de RA (conversa.json[0]["recebido"]), antes do
      filtro — informação de RA, sem filtro (como A).

Execuções de origem com status "falha" viram "falha" também (contam como não utilizáveis).
Uso (na raiz do repositório): python -X utf8 criar_2x2.py experimento execucoes_claude_hef execucoes_claude_hef_2x2 0 1
(processa só as pastas novas com crc32(nome) % n == k, para rodar em vários processos)."""
import json
import os
import sys
import zlib
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
ORIG, DEST = RAIZ / sys.argv[2], RAIZ / sys.argv[3]
K, N = int(sys.argv[4]), int(sys.argv[5])
sys.path.insert(0, str(RAIZ))
os.chdir(RAIZ)
from nucleo import funcoes as fn  # noqa: E402
from nucleo.cenario_regressao import filtrar  # noqa: E402
from nucleo.condicoes import extrair_codigo  # noqa: E402

# RC0 (auxiliar): a rodada 0 de RC (test_rodada0.py, já filtrado), só nas execuções de RC que
# tiveram retorno (rodadas >= 1) — para medir o efeito do retorno dentro da mesma execução.
NOVA = {"A": "AF", "RA": "RS", "RC": "RC0"}
DEST.mkdir(exist_ok=True)
for pasta in sorted(ORIG.iterdir()):
    if not (pasta / "meta.json").exists():
        continue
    tarefa, cond, rep = pasta.name.rsplit("__", 2)
    if cond not in NOVA:
        continue
    nome = f"{tarefa}__{NOVA[cond]}__{rep}"
    saida = DEST / nome
    if zlib.crc32(nome.encode()) % N != K or (saida / "meta.json").exists():
        continue
    m = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
    if cond == "RC" and not (m.get("rodadas") or 0) >= 1:
        continue
    m.update(run_id=nome, condicao=NOVA[cond], origem=pasta.name)
    codigo, nota = None, m["status"]
    if m["status"] == "ok" and cond == "A" and (pasta / "test_gerado.py").exists():
        codigo, removidos, erro = filtrar((pasta / "test_gerado.py").read_text(encoding="utf-8"),
                                          fn.carregar(m["funcao"]))
        m["removidos_total"] = len(removidos)
        if erro:
            m["aviso"] = f"filtro: {erro[-300:]}"
        nota = f"removidos={len(removidos)}" + (" erro" if erro else "")
    elif m["status"] == "ok" and cond == "RA":
        c0 = json.loads((pasta / "conversa.json").read_text(encoding="utf-8"))[0]
        codigo = extrair_codigo(c0["recebido"])
        m.update(chamadas=1, tokens_entrada=c0["tokens_entrada"], tokens_saida=c0["tokens_saida"])
        for k in ("rodadas", "removidos_total", "aviso"):
            m.pop(k, None)
        nota = "cru"
    elif m["status"] == "ok" and cond == "RC" and (pasta / "test_rodada0.py").exists():
        c0 = json.loads((pasta / "conversa.json").read_text(encoding="utf-8"))[0]
        codigo = (pasta / "test_rodada0.py").read_text(encoding="utf-8")
        m.update(chamadas=1, tokens_entrada=c0["tokens_entrada"], tokens_saida=c0["tokens_saida"],
                 rodadas_rc=m.pop("rodadas"))
        nota = "rodada0"
    saida.mkdir(exist_ok=True)
    if codigo is not None:
        (saida / "test_gerado.py").write_text(codigo, encoding="utf-8")
    (saida / "meta.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(nome, nota, flush=True)
