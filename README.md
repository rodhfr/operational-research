# Pesquisa Operacional — Programação Linear & Otimização

Repositório com implementações de otimização matemática aplicadas a problemas reais de negócio, desenvolvido para a disciplina de Pesquisa Operacional (UFPB). Cobre desde formulação de modelos LP até algoritmos de otimização implementados do zero com NumPy.

## Stack

- **Python 3.13** com gerenciamento de dependências via [`uv`](https://github.com/astral-sh/uv)
- **PuLP** — modelagem e resolução de programas lineares (interface com COIN-BC solver)
- **NumPy** — implementação manual do Simplex tabular
- **Matplotlib** — visualização de regiões viáveis e soluções gráficas

```bash
uv sync
```

## Problemas Implementados

| # | Problema | Técnica | Arquivo |
|---|----------|---------|---------|
| 1 | **Mistura de matérias-primas** — minimizar custo de produção de lingotes de metal com restrições de composição (Al, grafite, silício) | PuLP + `.lp` export | `lista/p1/` |
| 2 | **Min Z = x₁ − 2x₂** — enumeração de pontos extremos da região viável | Enumeração de vértices + gráfico | `lista/p2/` |
| 3 | **Max Z = x₁ + 3x₂** — problema ilimitado: detecção e análise gráfica | Resolução gráfica + PuLP | `lista/p3/` |
| 4 | **Duas fábricas de papel** — alocação de produção minimizando custo total | PuLP + visualização | `lista/p4/` |
| 5 | **Max Z = 3x₁ + 5x₂** — enumeração de todas as soluções básicas viáveis e não-viáveis | Enumeração de bases | `lista/p5/` |
| 6a | **Max Z = 4x₁ + 3x₂ + 6x₃** | **Simplex tabular implementado do zero** com NumPy | `lista/p6/p6a-simplex.py` |
| 6b | **Min Z = −x₁ + x₂ − 2x₃** — conversão Min→Max e aplicação do Simplex | Simplex tabular | `lista/p6/p6b-simplex.py` |
| 7 | **Min z = x₁ − 8x₂** com restrições ≥ | **Método do Big-M** | `lista/p7/` |
| 8 | **Max z = 4x₁ + 5x₂ − 3x₃** — igualdades e desigualdades mistas | **Método das Duas Fases** + verificação PuLP | `lista/p8/` |
| 9 | **Min z = x₁ + 3x₂ − x₃** — detecção de infactibilidade | Big-M + PuLP | `lista/p9/` |
| 10 | **Rede de produção e transporte** — SP e Recife → Salvador (hub) → Porto Alegre e Manaus | **Fluxo de custo mínimo** com conservação de fluxo em nós intermediários | `lista/p10/` |

### Extra

| Problema | Técnica | Arquivo |
|----------|---------|---------|
| **Problema da Dieta** — minimizar custo de merenda escolar respeitando restrições nutricionais | PuLP + export `.lp` | `lista/extra/p1-dietaproblema/` |

## Destaques Técnicos

**Simplex tabular do zero (p6, p7, p8):** implementação completa em NumPy com pivoteamento, razão mínima, detecção de solução ótima/ilimitada e impressão do tableau a cada iteração — sem usar nenhuma biblioteca de otimização.

**Método das Duas Fases (p8):** Fase 1 minimiza a soma das variáveis artificiais para encontrar uma solução básica viável; Fase 2 otimiza o objetivo original. O resultado é verificado contra PuLP para garantir corretude.

**Fluxo de custo mínimo (p10):** modelagem de rede com nó de transbordo (Salvador), restrições de conservação de fluxo por nó e função objetivo combinando custo de produção + custo de transporte.

## Como Executar

```bash
# Qualquer exercício diretamente
uv run python lista/p8/p8-duas-fases.py

# Exercícios com gráfico geram .png na respectiva pasta
uv run python lista/p2/p2-pl-grafico.py
```
