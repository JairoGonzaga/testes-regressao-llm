"""Cenário de regressão (declarado depois do diagnóstico de B/B2/B3, como mudança de metodologia).

Pergunta diferente da do cenário principal: o código atual está CORRETO e em produção; o agente
deve escrever testes de regressão que fixem o comportamento atual, para pegar mudanças futuras
(o bug humano do HEF faz o papel da "mudança futura que quebra").

  RA ("A + filtro"): 1 chamada. O modelo vê as regras E o código atual (referencia.py) e escreve
      um arquivo pytest. O agente roda o arquivo no código atual e REMOVE os testes que falham
      (num cenário de regressão o código atual é o oráculo, então isso é legítimo).
  RC (com retorno de mutantes): RA + até RODADAS_RC rodadas de retorno. Em cada rodada o agente
      roda a suíte contra os mutantes da metade "retorno" (nucleo/divisao_mutantes.py), conta ao
      modelo quais mudanças passaram despercebidas (linha original → linha mutada) e quais testes
      foram removidos, pede testes ADICIONAIS, junta, filtra de novo. Para cedo se nada sobreviver.

O agente nunca vê o bug humano nem os mutantes da metade "avaliacao" (usados só na medição).
"""

import ast
import json
import re
import tempfile
from pathlib import Path

from .condicoes import checar_coleta, extrair_codigo
from .divisao_mutantes import metade
from .pytest_exec import rodar_pytest

RODADAS_RC = 2
MAX_SOBREVIVENTES_MOSTRADOS = 15
MAX_FILTRAGENS = 3


def prompt_regressao(funcao) -> str:
    excecoes = ""
    if funcao.excecoes:
        excecoes = f"\nExceções que podem ser importadas de `alvo`: {', '.join(funcao.excecoes)}."
    codigo = funcao.referencia.read_text(encoding="utf-8").strip()
    return f"""Você vai criar testes de REGRESSÃO para a função abaixo.
O código atual está correto e em produção. Os testes devem fixar o comportamento atual, para
que qualquer mudança futura que altere esse comportamento seja detectada (o teste falha).

## Assinatura
```python
{funcao.assinatura}
```

## Como importar
```python
{funcao.linha_importacao}
```{excecoes}

## Regras de negócio
{funcao.regras_md.strip()}

## Código atual (correto)
```python
{codigo}
```

## O que se espera dos testes
- Cubra todas as regras (R1, R2, …) e todos os caminhos do código (cada if/else, laço, retorno).
- Inclua valores-limite dos dois lados de cada comparação do código e entradas inválidas
  sempre que as regras ou o código as tratarem.
- Os valores esperados devem ser os que o código atual devolve.

## Formato da resposta
Responda com UM arquivo pytest completo, dentro de um único bloco ```python ... ```.
- Use apenas pytest e a biblioteca padrão do Python.
- Importe a função exatamente como indicado acima.
- Coloque o identificador da regra no nome de cada teste (por exemplo, `test_r2_...`)."""


def prompt_retorno(removidos: list, sobreviventes: list, n_mutantes: int) -> str:
    partes = ["Rodamos o seu arquivo de testes."]
    if removidos:
        partes.append(f"\n{len(removidos)} teste(s) FALHARAM no código atual (que está correto) e foram removidos:")
        partes += [f"- {n}: {m}" for n, m in removidos[:15]]
    if sobreviventes:
        partes.append(f"\nDepois aplicamos {n_mutantes} versões modificadas da função (uma mudança pequena "
                      f"cada). Seus testes NÃO detectaram {len(sobreviventes)} delas (todos passaram):")
        partes += [f"- {s}" for s in sobreviventes[:MAX_SOBREVIVENTES_MOSTRADOS]]
        if len(sobreviventes) > MAX_SOBREVIVENTES_MOSTRADOS:
            partes.append(f"- … e mais {len(sobreviventes) - MAX_SOBREVIVENTES_MOSTRADOS}.")
        partes.append("\nAlgumas mudanças podem não alterar o comportamento (são equivalentes ao original); "
                      "ignore essas.")
    partes.append("""
Escreva testes ADICIONAIS que passem no código atual e falhem nas versões modificadas acima.
Responda com um único bloco ```python ... ``` contendo SÓ os testes novos (com os imports que
eles usam), com nomes de teste que ainda não existem no arquivo.""")
    return "\n".join(partes)


# ---------------------------------------------------------------------------------
# Execução e filtro
# ---------------------------------------------------------------------------------
def _rodar(codigo: str, alvo: Path, funcao) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        arq = Path(tmp) / "t.py"
        arq.write_text(codigo, encoding="utf-8")
        return rodar_pytest(arq, alvo, funcao.nome_funcao)


def _base(nodeid: str):
    """'test_gerado.py::Classe::test_x[1]' → ('Classe', 'test_x'); sem classe → (None, 'test_x')."""
    partes = [re.sub(r"\[.*\]$", "", p) for p in nodeid.split("::")[1:]]
    if not partes:
        return None
    return (partes[0], partes[-1]) if len(partes) >= 2 else (None, partes[0])


def _e_funcao(no):
    return isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef))


def remover_testes(codigo: str, alvos: set) -> str:
    """Remove (via AST) as funções de teste de nível superior / métodos de classe listados."""
    arvore = ast.parse(codigo)
    linhas = codigo.splitlines(keepends=True)
    cortes = []
    for no in arvore.body:
        if _e_funcao(no) and (None, no.name) in alvos:
            cortes.append(no)
        elif isinstance(no, ast.ClassDef):
            metodos = [m for m in no.body if _e_funcao(m) and (no.name, m.name) in alvos]
            sobram = [m for m in no.body if _e_funcao(m) and m not in metodos and m.name.startswith("test")]
            if metodos and not sobram:
                cortes.append(no)          # a classe ficaria sem testes: sai inteira
            else:
                cortes += metodos
    for no in sorted(cortes, key=lambda n: n.lineno, reverse=True):
        ini = min([d.lineno for d in no.decorator_list] + [no.lineno]) - 1
        linhas[ini:no.end_lineno] = []
    return "".join(linhas)


def filtrar(codigo: str, funcao) -> tuple:
    """Roda no código atual e remove os testes que falham. Devolve (codigo, removidos, erro)."""
    removidos = []
    for _ in range(MAX_FILTRAGENS):
        try:
            compile(codigo, "t.py", "exec")
        except SyntaxError as e:
            return codigo, removidos, f"SyntaxError: {e}"
        r = _rodar(codigo, funcao.referencia, funcao)
        if r["timeout"]:
            return codigo, removidos, "tempo esgotado no código atual"
        if r["erros_coleta"]:
            return codigo, removidos, r["erros_coleta"][0]["erro"][-500:]
        falhos = {n: o for n, o in r["resultados"].items() if o not in ("passed", "skipped")}
        if not falhos:
            return codigo, removidos, None
        msgs = r.get("mensagens", {})
        removidos += [(n.split("::", 1)[-1], " ".join(str(msgs.get(n, o)).split())[:160]) for n, o in falhos.items()]
        novo = remover_testes(codigo, {b for b in map(_base, falhos) if b})
        if novo == codigo:
            return codigo, removidos, "não consegui remover os testes que falham"
        codigo = novo
    return codigo, removidos, "testes continuam falhando depois do filtro"


def sobreviventes_retorno(codigo: str, funcao) -> tuple:
    r = _rodar(codigo, funcao.referencia, funcao)
    validos = {n for n, o in r["resultados"].items() if o == "passed"}
    mutantes = metade(funcao, "retorno")
    if not validos:
        return mutantes, len(mutantes)
    vivos = []
    for m in mutantes:
        rm = _rodar(codigo, m, funcao)
        if rm["timeout"] or rm["erros_coleta"]:
            continue                      # quebrou/travou: conta como detectado
        if all(rm["resultados"].get(n) == "passed" for n in validos):
            vivos.append(m)
    return vivos, len(mutantes)


def descrever_mutante(m: Path, funcao) -> str:
    indice = json.loads((funcao.pasta_mutantes / "indice.json").read_text(encoding="utf-8"))
    info = indice.get(m.stem, {})
    linha = info.get("linha")
    ref = funcao.referencia.read_text(encoding="utf-8").splitlines()
    mut = m.read_text(encoding="utf-8").splitlines()
    if linha and len(ref) == len(mut) and 0 < linha <= len(ref) and ref[linha - 1] != mut[linha - 1]:
        return f"linha {linha}: `{ref[linha - 1].strip()}` → `{mut[linha - 1].strip()}`"
    return f"linha {linha}: {info.get('descricao', m.stem)}"


def juntar(codigo: str, novo: str, rodada: int):
    """Acrescenta os testes novos ao arquivo (renomeando colisões). None se a resposta não compila."""
    try:
        existentes = {n.name for n in ast.parse(codigo).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        novos = {n.name for n in ast.parse(novo).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    except SyntaxError:
        return None
    for nome in novos & existentes:
        novo = re.sub(rf"^((?:def|class)\s+){re.escape(nome)}\b", rf"\g<1>{nome}_r{rodada}", novo, flags=re.M)
    return codigo.rstrip() + f"\n\n\n# ---- testes adicionais (rodada {rodada}) ----\n" + novo


# ---------------------------------------------------------------------------------
# As condições
# ---------------------------------------------------------------------------------
def _regressao(funcao, cliente, pasta: Path, contexto: dict, reg, rodadas: int) -> dict:
    log = []
    mensagens = [{"role": "user", "content": prompt_regressao(funcao)}]
    resp = reg.chamar(cliente, mensagens, contexto)
    mensagens.append({"role": "assistant", "content": resp.texto})
    codigo, removidos, erro = filtrar(extrair_codigo(resp.texto), funcao)
    log.append({"rodada": 0, "removidos": [n for n, _ in removidos], "erro": erro})
    (pasta / "test_rodada0.py").write_text(codigo, encoding="utf-8")

    for k in range(1, rodadas + 2):
        if erro:
            break
        vivos, n_mut = sobreviventes_retorno(codigo, funcao)
        log[-1].update(mutantes_retorno=n_mut, sobreviventes_retorno=[m.stem for m in vivos])
        if not vivos or k > rodadas:
            break
        mensagens.append({"role": "user", "content": prompt_retorno(
            removidos, [descrever_mutante(m, funcao) for m in vivos], n_mut)})
        resp = reg.chamar(cliente, mensagens, contexto)
        mensagens.append({"role": "assistant", "content": resp.texto})
        candidato = juntar(codigo, extrair_codigo(resp.texto), k)
        if candidato is None:
            removidos = []
            log.append({"rodada": k, "removidos": [], "erro": None, "descartada": "resposta não compila"})
            continue
        candidato, removidos, erro_k = filtrar(candidato, funcao)
        log.append({"rodada": k, "removidos": [n for n, _ in removidos], "erro": None,
                    **({"descartada": erro_k[-300:]} if erro_k else {})})
        if not erro_k:
            codigo = candidato             # rodada que quebra a coleta é descartada
        (pasta / f"test_rodada{k}.py").write_text(codigo, encoding="utf-8")

    (pasta / "validacao_plano.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
    (pasta / "test_gerado.py").write_text(codigo, encoding="utf-8")
    info = {"status": "ok", "rodadas": len(log) - 1, "removidos_total": sum(len(l["removidos"]) for l in log)}
    if erro:
        info["aviso"] = f"filtro: {erro[-300:]}"
    else:
        coleta = checar_coleta(funcao, codigo)
        if coleta:
            info["aviso"] = f"coleta: {coleta[-300:]}"
    return info


def condicao_ra(funcao, cliente, pasta, contexto, reg):
    return _regressao(funcao, cliente, pasta, contexto, reg, rodadas=0)


def condicao_rc(funcao, cliente, pasta, contexto, reg):
    return _regressao(funcao, cliente, pasta, contexto, reg, rodadas=RODADAS_RC)
