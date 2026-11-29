"""Divide as 148 tarefas de teste (as 149 aprovadas menos a hef115, excluída por erro de conversão)
em duas metades com semente fixa: AJUSTE2 (diagnóstico e ajuste de B3/R) e TESTE2 (medição final).
Uso: py -X utf8 dividir_metades.py <experimento>"""
import json, random, sys
from pathlib import Path
raiz = Path(sys.argv[1])
ap = [t for t in json.loads((raiz / "tarefas_teste.json").read_text(encoding="utf-8"))["aprovadas"] if t != "hef115_max_fill"]
ap = sorted(ap)
random.Random(20261127).shuffle(ap)
meio = len(ap) // 2
saida = {"semente": 20261127, "criterio": "149 aprovadas menos hef115_max_fill; embaralhadas e cortadas ao meio",
         "ajuste2": sorted(ap[:meio]), "teste2": sorted(ap[meio:])}
(raiz / "metades.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(saida["ajuste2"]), len(saida["teste2"]))
