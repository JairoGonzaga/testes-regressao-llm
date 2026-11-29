"""Condição B2 — versão 2 do agente (plano JSON → testes por template).

Declarada DEPOIS da coleta com DeepSeek nas 5 funções originais + 11 do HumanEvalFix
montadas à mão (conjunto de AJUSTE). Deve ser avaliada só em tarefas que não estavam nesse
conjunto. Os arquivos congelados (prompts.py, plano.py, condicoes.py, config.py) não mudam:
B2 reaproveita o mesmo contexto, validação e template de B e acrescenta só o que segue.

Fraquezas de B encontradas no ajuste e o que B2 muda:
  1. B gerava menos testes que A (mediana 25 × 44 nas funções originais) e perdia mutantes
     e fronteiras. → o prompt pede um plano ABRANGENTE (mín. MIN_CASOS casos, várias
     entradas por regra, todas as fronteiras), e, se o plano válido vier com menos de
     MIN_CASOS casos, o agente faz UMA chamada de complemento pedindo casos NOVOS, que são
     validados e somados ao plano.
  2. B escrevia tuplas como listas JSON (bf: 100% de falso alarme, porque [..] != (..)).
     → o prompt explica que listas JSON viram `list` em Python e que tuplas (e sets) exigem
     {"$expr": "(...)"}; e a validação recusa (com pedido de reparo) um retorno em lista
     quando a ASSINATURA anota retorno tuple/Tuple — checagem só sobre a assinatura, sem
     executar a função.
Como em B, o agente nunca roda os testes na referência.
"""

import json
import re
from pathlib import Path

from . import config, prompts
from .condicoes import checar_coleta
from .plano import PlanoInvalido, extrair_json, renderizar_testes, validar_plano

MIN_CASOS = 20
CHAMADAS_COMPLEMENTO = 1  # além de config.MAX_CHAMADAS

ORIENTACOES_B2 = f"""

## Orientações adicionais (versão 2)
- Faça um plano ABRANGENTE: pelo menos {MIN_CASOS} casos no total, com várias entradas
  diferentes para cada regra, todos os valores-limite que as regras definem (dos dois lados
  de cada limite) e as entradas inválidas previstas. Casos repetidos não contam.
- Tipos importam: em Python `[1, 2] != (1, 2)`. Uma lista JSON vira `list`. Se as regras ou a
  assinatura indicam que a função devolve (ou recebe) uma TUPLA, escreva o valor como
  {{"$expr": "('a', 'b')"}} — e a tupla vazia como {{"$expr": "()"}}. Para `set`, use
  {{"$expr": "{{1, 2}}"}}; para `dict` com chaves não-string, use $expr também.
- Para números reais, escreva o valor exato que as regras determinam (o teste usa
  pytest.approx para floats no nível de cima)."""


def prompt_plano_b2(funcao) -> str:
    return prompts.prompt_plano(funcao) + ORIENTACOES_B2


def prompt_complemento(n: int, ja: list) -> str:
    resumo = "\n".join(f"- {c['regra']}: {json.dumps(c['entrada'], ensure_ascii=False)[:160]}" for c in ja[:80])
    return f"""O plano é válido, mas tem só {n} casos; o mínimo é {MIN_CASOS}.
Acrescente pelo menos {MIN_CASOS - n} casos NOVOS (entradas diferentes das já usadas),
priorizando valores-limite, combinações ainda não cobertas e entradas inválidas previstas
pelas regras. Entradas já usadas:
{resumo}

Responda APENAS com o JSON {{"casos": [ ... ]}} contendo SOMENTE os casos novos."""


def _retorno_tupla(funcao) -> bool:
    m = re.search(r"->\s*(.+?)\s*:?\s*$", funcao.assinatura.strip())
    return bool(m and re.match(r"(typing\.)?(tuple|Tuple)\b", m.group(1)))


def validar_b2(dados, funcao):
    validos, erros = validar_plano(dados, funcao)
    if _retorno_tupla(funcao):
        ok = []
        for c in validos:
            if isinstance(c["esperado"].get("retorno"), list):
                erros.append(f"caso {c['id']}: a assinatura diz que o retorno é uma tupla, mas o esperado é uma "
                             f"lista JSON (vira list em Python). Use {{\"$expr\": \"(...)\"}}.")
            else:
                ok.append(c)
        validos = ok
    return validos, erros


def _chave(c):
    return json.dumps(c["entrada"], sort_keys=True, ensure_ascii=False)


def condicao_b2(funcao, cliente, pasta: Path, contexto: dict, reg) -> dict:
    mensagens = [{"role": "user", "content": prompt_plano_b2(funcao)}]
    tentativas, melhor, melhor_erros, final = [], [], [], None
    while reg.chamadas < config.MAX_CHAMADAS and reg.tempo_total_s < config.TEMPO_MAX_EXECUCAO_S:
        resp = reg.chamar(cliente, mensagens, contexto)
        mensagens.append({"role": "assistant", "content": resp.texto})
        try:
            validos, erros = validar_b2(extrair_json(resp.texto), funcao)
        except PlanoInvalido as e:
            validos, erros = [], [str(e)]
        if len(validos) >= len(melhor):
            melhor, melhor_erros = validos, erros
        reparo = None
        if not erros:
            erro_coleta = checar_coleta(funcao, renderizar_testes(validos, funcao))
            if erro_coleta is None:
                final = validos
                tentativas.append({"chamada": reg.chamadas, "casos_validos": len(validos), "erros": []})
                break
            erros = [f"erro de coleta: {erro_coleta[-300:]}"]
            reparo = prompts.prompt_reparo_coleta(erro_coleta)
        tentativas.append({"chamada": reg.chamadas, "casos_validos": len(validos), "erros": erros})
        if reg.chamadas < config.MAX_CHAMADAS:
            mensagens.append({"role": "user", "content": reparo or prompts.prompt_reparo_plano(erros)})
    reparos = max(0, reg.chamadas - 1)

    descartados = 0
    if final is None and melhor:
        if checar_coleta(funcao, renderizar_testes(melhor, funcao)) is None:
            final = melhor
            descartados = len(melhor_erros)

    complementados = 0
    if final is not None and len(final) < MIN_CASOS:
        for _ in range(CHAMADAS_COMPLEMENTO):
            mensagens.append({"role": "user", "content": prompt_complemento(len(final), final)})
            resp = reg.chamar(cliente, mensagens, contexto)
            mensagens.append({"role": "assistant", "content": resp.texto})
            try:
                novos, erros_c = validar_b2(extrair_json(resp.texto), funcao)
            except PlanoInvalido as e:
                novos, erros_c = [], [str(e)]
            vistos = {_chave(c) for c in final}
            usados = {c["id"] for c in final}
            aceitos = []
            for c in novos:
                if _chave(c) in vistos:
                    continue
                vistos.add(_chave(c))
                cid, k = c["id"], 2
                while cid in usados:
                    cid, k = f"{c['id']}_{k}", k + 1
                usados.add(cid)
                aceitos.append(dict(c, id=cid))
            if aceitos and checar_coleta(funcao, renderizar_testes(final + aceitos, funcao)) is None:
                final = final + aceitos
                complementados += len(aceitos)
            tentativas.append({"chamada": reg.chamadas, "complemento": True, "casos_novos": len(aceitos),
                               "erros": erros_c})

    (pasta / "validacao_plano.json").write_text(json.dumps(tentativas, ensure_ascii=False, indent=1),
                                                encoding="utf-8")
    if final is None:
        return {"status": "falha", "erro": "nenhum plano válido dentro do limite de chamadas", "reparos": reparos}
    (pasta / "plano.json").write_text(json.dumps({"casos": final}, ensure_ascii=False, indent=1),
                                      encoding="utf-8")
    cabecalho = f"Testes gerados pela condição B2 (agente v2) para {funcao.nome}."
    (pasta / "test_gerado.py").write_text(renderizar_testes(final, funcao, cabecalho), encoding="utf-8")
    return {"status": "ok", "reparos": reparos, "casos_plano": len(final), "casos_descartados": descartados,
            "casos_complemento": complementados}
