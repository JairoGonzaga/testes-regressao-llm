"""Rodada geral: gera e avalia em paralelo, por fatias de tarefas.

Uso: python -X utf8 rodada_geral.py experimento <saida> <repeticoes> <processos>
     [--condicoes A,RA,RC] [--metade ajuste2|teste2] [--lancador rodar_claude.py]
     (modo interno) --avaliar <k> <n>
Fase 1: geração (rodar_claude.py por fatia de tarefas; precisa de ANTHROPIC_API_KEY no ambiente).
Fase 2: avaliação (referência, bug humano, mutantes) de cada execução sem resultado.json, em fatias.
Tarefas: as aprovadas em experimento/tarefas_teste.json (ou só uma metade de metades.json).
Só a avaliação (sem API): python -X utf8 rodada_geral.py experimento <saida> x 1 --avaliar 0 1
"""
import json
import subprocess
import sys
import zlib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ, SAIDA = Path(sys.argv[1]).resolve(), sys.argv[2]


def avaliar_fatia(k, n):
    sys.path.insert(0, str(RAIZ))
    import os
    os.chdir(RAIZ)
    from nucleo import funcoes as fn
    from nucleo.avaliacao import avaliar, salvar
    for pasta in sorted((RAIZ / SAIDA).iterdir()):
        if not (pasta / "meta.json").exists() or (pasta / "resultado.json").exists():
            continue
        if zlib.crc32(pasta.name.encode()) % n != k:
            continue
        meta = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
        if meta.get("status") != "ok" or not (pasta / "test_gerado.py").exists():
            continue
        try:
            r = avaliar(fn.carregar(meta["funcao"]), pasta / "test_gerado.py", pasta_saida=pasta / "pytest")
            salvar(r, pasta / "resultado.json")
            print(pasta.name, "ok" if r["utilizavel"] else r["motivo"], flush=True)
        except Exception as e:  # noqa: BLE001
            print(pasta.name, "ERRO", repr(e)[:200], flush=True)


def main():
    rep, n = sys.argv[3], int(sys.argv[4])
    conds = sys.argv[sys.argv.index("--condicoes") + 1] if "--condicoes" in sys.argv else "A,RA,RC"
    if "--metade" in sys.argv:  # ajuste2 ou teste2 (experimento/metades.json)
        chave = sys.argv[sys.argv.index("--metade") + 1]
        tarefas = json.loads((RAIZ / "metades.json").read_text(encoding="utf-8"))[chave]
    else:
        tarefas = json.loads((RAIZ / "tarefas_teste.json").read_text(encoding="utf-8"))["aprovadas"]
    fatias = [tarefas[i::n] for i in range(n)]
    lancador = sys.argv[sys.argv.index("--lancador") + 1] if "--lancador" in sys.argv else "rodar_claude.py"
    print(f"{len(tarefas)} tarefas × {conds} × {rep} repetições, {n} processos", flush=True)
    procs = [subprocess.Popen([sys.executable, "-X", "utf8", str(AQUI / lancador), str(RAIZ), SAIDA,
                               ",".join(f), rep, "--condicoes", conds],
                              stdout=open(AQUI / f"geral_gerar_{i}.log", "w", encoding="utf-8"),
                              stderr=subprocess.STDOUT) for i, f in enumerate(fatias) if f]
    print("geração:", [p.wait() for p in procs], flush=True)
    procs = [subprocess.Popen([sys.executable, "-X", "utf8", __file__, str(RAIZ), SAIDA, "--avaliar", str(i), str(n)],
                              stdout=open(AQUI / f"geral_avaliar_{i}.log", "w", encoding="utf-8"),
                              stderr=subprocess.STDOUT) for i in range(n)]
    print("avaliação:", [p.wait() for p in procs], flush=True)


if __name__ == "__main__":
    if "--avaliar" in sys.argv:
        i = sys.argv.index("--avaliar")
        avaliar_fatia(int(sys.argv[i + 1]), int(sys.argv[i + 2]))
    else:
        main()
