"""Roda gerar.py com um Gemma do Google AI Studio (nível gratuito), sem gravar a chave em disco
nem exibi-la. Mesma interface de rodar_deepseek.py:

  python -X utf8 rodar_gemma.py <poc_real> <saida> <funcoes> <repeticoes> [--condicoes A,B] [--so-testar]

Chave, nesta ordem: variável GEMINI_API_KEY ou GOOGLE_API_KEY deste processo; a mesma variável
gravada com `setx` (registro HKCU\\Environment, que processos já abertos não enxergam).
Só o status HTTP é impresso.
Modelo: $MODELO_GEMMA; sem ele, o maior Gemma "-it" que a chave lista.
Ritmo: $INTERVALO_MIN_S (padrão 12 s entre chamadas, somando todos os processos) e espera de
$ESPERA_429_S (padrão 65 s) a cada 429 por minuto, até $TENTATIVAS_429 (padrão 6) vezes.
O Gemma não aceita instrução de sistema nessa API: o texto de sistema vai no início da 1ª mensagem.
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ, SAIDA, FUNCOES, REP = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3], sys.argv[4]
URL = "https://generativelanguage.googleapis.com/v1beta/openai"
NOMES = ("GEMINI_API_KEY", "GOOGLE_API_KEY")


def candidatas():
    vistas = []
    for n in NOMES:
        if os.environ.get(n):
            vistas.append(os.environ[n])
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            for n in NOMES:
                try:
                    vistas.append(winreg.QueryValueEx(k, n)[0])
                except OSError:
                    pass
    except ImportError:
        pass
    return list(dict.fromkeys(v.strip() for v in vistas if v and v.strip()))


def pedir(chave, caminho, corpo=None):
    req = urllib.request.Request(URL + caminho, data=json.dumps(corpo).encode() if corpo else None,
                                 method="POST" if corpo else "GET",
                                 headers={"Authorization": "Bearer " + chave, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:  # noqa: BLE001
        return type(e).__name__, None


def tamanho(nome):
    m = re.search(r"(\d+(?:\.\d+)?)b", nome)
    return float(m.group(1)) if m else 0.0


cands = candidatas()
print(f"{len(cands)} chave(s) candidata(s)")
escolhida, modelos = None, []
for n, k in enumerate(cands, 1):
    st, d = pedir(k, "/models")
    print(f"  candidata {n}: HTTP {st} ao listar modelos")
    if st == 200:
        escolhida = k
        modelos = sorted(m["id"].removeprefix("models/") for m in d.get("data", []) if "gemma" in m["id"].lower())
        break
if not escolhida:
    sys.exit("nenhuma chave ativa")
print("Gemma disponíveis:", ", ".join(modelos) or "nenhum")
MODELO = os.environ.get("MODELO_GEMMA") or max((m for m in modelos if m.endswith("-it")), key=tamanho, default=None)
if not MODELO:
    sys.exit("nenhum Gemma disponível para esta chave; defina MODELO_GEMMA")
print("modelo:", MODELO)

if "--so-testar" in sys.argv:
    st, d = pedir(escolhida, "/chat/completions",
                  {"model": MODELO, "max_tokens": 5, "messages": [{"role": "user", "content": "Responda só: ok"}]})
    print(f"chamada de teste: HTTP {st}", (d or {}).get("usage", ""))
    sys.exit(0 if st == 200 else 1)

env = dict(os.environ, PROVEDOR="openai", OPENAI_BASE_URL=URL, MODELO=MODELO, OPENAI_API_KEY=escolhida,
           CORPO_EXTRA_JSON="{}", SISTEMA_NO_USUARIO="1",
           INTERVALO_MIN_S=os.environ.get("INTERVALO_MIN_S", "12"),
           ESPERA_429_S=os.environ.get("ESPERA_429_S", "65"),
           TENTATIVAS_429=os.environ.get("TENTATIVAS_429", "6"),
           PASTA_RITMO=str(AQUI / "ritmo_gemma"),
           PYTHONPATH=str(AQUI / "shim_openai"))  # SDK openai não instalado
cmd = [sys.executable, "-X", "utf8", "gerar.py", "--funcoes", FUNCOES, "--repeticoes", REP, "--saida", SAIDA]
if "--condicoes" in sys.argv:
    cmd += ["--condicoes", sys.argv[sys.argv.index("--condicoes") + 1]]
sys.exit(subprocess.run(cmd, cwd=RAIZ, env=env).returncode)
