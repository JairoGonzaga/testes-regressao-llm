"""Roda experimento/gerar.py com um Claude pela API da Anthropic (SDK oficial `anthropic`).

  python -X utf8 rodar_claude.py <experimento> <saida> <funcoes> <repeticoes> [--condicoes A,RA,RC] [--so-testar]

Chave: ANTHROPIC_API_KEY do ambiente deste processo (nunca é gravada em arquivo).
Modelo: $MODELO_CLAUDE; padrão claude-haiku-5-5. Raciocínio desligado (thinking disabled).
Repetições em 429/5xx: as do próprio SDK.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

RAIZ, SAIDA, FUNCOES, REP = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3], sys.argv[4]
MODELO = os.environ.get("MODELO_CLAUDE", "claude-haiku-5-5")
EXTRA = {"thinking": {"type": "disabled"}}

if not os.environ.get("ANTHROPIC_API_KEY"):
    sys.exit("ANTHROPIC_API_KEY não está definida neste processo")
print("modelo:", MODELO)

if "--so-testar" in sys.argv:
    import anthropic
    try:
        r = anthropic.Anthropic().messages.create(
            model=MODELO, max_tokens=16, extra_body=EXTRA,
            messages=[{"role": "user", "content": "Responda só: ok"}])
        print(f"chamada de teste: ok, stop_reason={r.stop_reason}, "
              f"tokens entrada={r.usage.input_tokens} saída={r.usage.output_tokens}")
        sys.exit(0)
    except anthropic.APIStatusError as e:
        print(f"chamada de teste: HTTP {e.status_code} ({type(e).__name__})")
    except anthropic.APIConnectionError as e:
        print(f"chamada de teste: sem conexão ({type(e).__name__})")
    sys.exit(1)

env = dict(os.environ, PROVEDOR="anthropic", MODELO=MODELO, CORPO_EXTRA_JSON=json.dumps(EXTRA))
cmd = [sys.executable, "-X", "utf8", "gerar.py", "--funcoes", FUNCOES, "--repeticoes", REP, "--saida", SAIDA]
if "--condicoes" in sys.argv:
    cmd += ["--condicoes", sys.argv[sys.argv.index("--condicoes") + 1]]
sys.exit(subprocess.run(cmd, cwd=RAIZ, env=env).returncode)
