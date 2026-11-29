# Arquivo — condições e versões abandonadas

Nada aqui é usado pela linha principal (A, RA, RC em `../experimento/`). Fica guardado para
reprodução e consulta.

## Condições B, B2 e B3 (plano estruturado)

| Condição | Ideia | Onde está o código |
|---|---|---|
| **B** | O modelo escreve um plano em JSON (casos de teste com entrada e saída esperada) e os testes saem de um template. | `condicao_b` em `../experimento/nucleo/condicoes.py` (arquivo congelado, continua no núcleo) |
| **B2** | B com plano abrangente (mínimo de casos), uma chamada de complemento e correção de tuplas via `$expr`. | `nucleo/condicao_b2.py` |
| **B3** | Oráculo verificado por execução: o modelo propõe só entradas; várias implementações independentes, escritas a partir das regras, são executadas, e um caso só fica se todas concordam. O agente nunca vê a referência. | `nucleo/condicao_b3.py` (`condicao_b3.py.v1` é a versão anterior) |

**Por que foram arquivadas:** nenhuma das três superou a condição A (só especificação) em
sucesso, enquanto RA e RC — que veem o código correto e filtram os testes que falham nele —
zeraram os falsos alarmes. A linha principal passou a ser A × RA × RC.

### Resultados históricos (claude-haiku-5-5, 149 tarefas do HumanEvalFix, 2682 execuções)

Sucesso = pega o bug humano com 0 falso alarme. Média por tarefa; IC 95% por bootstrap sobre tarefas.

| | A | B | B2 | B3 | RA | RC |
|---|---|---|---|---|---|---|
| Sucesso | 78.7% | 68.2% | 38.9% | 75.8% | 98.7% | 98.7% |
| Execuções com falso alarme | 18.2% | 30.0% | 59.5% | 22.7% | 0.0% | 0.0% |
| Detecção do bug humano | 95.7% | 93.5% | 94.9% | 97.5% | 98.7% | 98.7% |

Tabelas completas, diferenças pareadas (Wilcoxon + Holm) e gráficos:
`resultados_6_condicoes/completo/resumo.md` (todos os mutantes) e
`resultados_6_condicoes/teste2/` (só a metade de teste das tarefas).

### Como rodar de novo

1. Copie `nucleo/condicao_b2.py` e `nucleo/condicao_b3.py` para `../experimento/nucleo/`.
2. Use `gerar_6_condicoes.py` no lugar de `../experimento/gerar.py` (copie para `../experimento/`).
3. `--condicoes A,B,B2,B3,RA,RC`.

As execuções brutas de B/B2/B3 ficam em `execucoes_b/` (quando incluídas).

## Outros arquivos

- `gerar.py.antes_b3`, `gerar.py.antes_regressao`, `rodada_geral.py.antes_b3`: versões anteriores dos scripts.
- `analisar.py`, `analisar_v6.py`, `analisar_geral.py`, `comparar_b3_r1.py`, `revisao.py`: análises
  das fases anteriores (substituídas por `../analisar_2x2.py`).
- `montar_hef.py`: primeira versão da montagem das tarefas (substituída por `../preparo/montar_hef_todas.py`).
- `rodar_gemma.py` e `outros_provedores/`: testes exploratórios com outros modelos.
