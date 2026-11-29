# Testes de regressão gerados por LLM

Um LLM consegue escrever testes de unidade que **pegam um bug real sem dar falso alarme**?
E ajuda deixar o modelo ver o código correto (testes de regressão) em vez de só a especificação?

Experimento com tarefas do [HumanEvalFix](https://huggingface.co/datasets/bigcode/humanevalpack)
(Python: função correta, versão com bug escrito por humano, docstring e testes) e 17 funções
próprias, usando `claude-haiku-5-5` sem raciocínio.

## Condições

| Condição | O que o modelo vê | Filtro |
|---|---|---|
| **A** | só a especificação (`regras.md`) | — |
| **RA** | especificação + código correto (`referencia.py`) | testes que falham na referência são removidos |
| **RC** | igual a RA, mais até 2 rodadas de retorno com os mutantes que sobreviveram (metade "retorno" dos mutantes) | idem |

### Desenho 2×2 (separa "ver o código" de "filtrar")

|  | sem filtro | com filtro |
|---|---|---|
| **só especificação** | A | **AF** = testes de A passados pelo filtro de RA |
| **vê o código** | **RS** = 1ª resposta crua de RA | RA |

AF e RS são montados a partir das execuções já feitas (`criar_2x2.py`), sem chamada nova à API.
**RC0** = rodada 0 de RC (antes do retorno), só nas execuções em que houve retorno — mede o efeito
do retorno dentro da mesma execução.

## Métricas

Unidade de análise: a **tarefa** (média das repetições).

- **Sucesso** = execução utilizável **e** 0 falsos alarmes (nenhum teste falha na referência) **e** detecta o bug humano.
- Detecção do bug humano; falsos alarmes; execuções utilizáveis; número de testes.
- **Mutation score** na metade "avaliação" dos mutantes (a metade "retorno" é a que RC vê, por isso fica de fora).
- Custo por execução (tokens × preço do modelo).
- IC 95% por bootstrap sobre tarefas (semente 20261127); diferenças pareadas com Wilcoxon e correção de Holm.

## Estrutura

```
rodar_claude.py        roda experimento/gerar.py com a API da Anthropic
rodada_geral.py        gera e avalia em paralelo, por fatias de tarefas
criar_2x2.py           monta AF, RS e RC0 a partir de execuções existentes (sem API)
analisar_2x2.py        tabelas, testes estatísticos e gráficos
experimento/
  gerar.py             geração (condições A, RA, RC)
  executar.py          avaliação isolada de uma pasta de execuções
  verificar_gabarito.py confere que o gabarito de cada tarefa passa na referência e falha no bug
  nucleo/              prompts, condições, filtro/retorno (cenario_regressao.py), avaliação, mutantes
  funcoes/<tarefa>/    regras.md, referencia.py, defeitos/, mutantes/, gabarito.json
  tarefas_teste.json   tarefas aprovadas na triagem
  metades.json         divisão das tarefas em ajuste2 / teste2
  execucoes_claude_hef/      execuções A, RA, RC (3 repetições)
  execucoes_claude_hef_2x2/  execuções AF, RS, RC0
preparo/               scripts que montaram as tarefas a partir do HumanEvalFix
resultados/            saídas de analisar_2x2.py
arquivo/               condições B/B2/B3 e versões antigas (veja arquivo/README.md)
```

Cada execução fica em `<tarefa>__<condição>__r<n>/` com `meta.json` (modelo, tokens, tempo, status),
`conversa.json` (tudo o que foi enviado e recebido), `test_gerado.py` e `resultado.json` (métricas).

## Como rodar

Requisitos: Python 3 e `pip install -r requirements.txt`.

```powershell
# chave só no terminal (nunca em arquivo)
$env:ANTHROPIC_API_KEY = "<sua chave>"

# 1. testar a chave
python -X utf8 rodar_claude.py experimento x x 1 --so-testar

# 2. gerar e avaliar: 3 repetições, 8 processos
python -X utf8 rodada_geral.py experimento execucoes_claude_hef 3 8 --condicoes A,RA,RC

# 3. montar AF / RS / RC0 (sem API) e avaliá-los
python -X utf8 criar_2x2.py experimento execucoes_claude_hef execucoes_claude_hef_2x2 0 1
python -X utf8 rodada_geral.py experimento execucoes_claude_hef_2x2 x 1 --avaliar 0 1

# 4. análise
python -X utf8 analisar_2x2.py experimento resultados/2x2 execucoes_claude_hef,execucoes_claude_hef_2x2
```

Para testar a tubulação sem gastar nada: `PROVEDOR=fake` (padrão) em `experimento/gerar.py`;
a saída vai para `experimento/execucoes_fake/`. Configurações opcionais: `experimento/.env.exemplo`.

## Resultados

<!-- RESULTADOS_2X2 -->

## Dados e licença

As tarefas `hefNNN_*` vêm do **HumanEvalFix** (parte do HumanEvalPack, BigCode), licença MIT:
Muennighoff et al., *OctoPack: Instruction Tuning Code Large Language Models*, 2023.
Os mutantes, a triagem e as 17 funções próprias foram gerados neste projeto.
