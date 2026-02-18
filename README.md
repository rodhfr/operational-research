# Pesquisa Operacional - UFPB

Repositório com as soluções da lista de exercícios da disciplina de Pesquisa Operacional.

## Dependências

- Python >= 3.13
- PuLP (solver de programação linear)
- NumPy
- Matplotlib

```bash
uv sync
```

## Lista de Exercícios

| #  | Descrição | Método | Arquivo |
|----|-----------|--------|---------|
| 1  | Mistura de matérias-primas para lingotes de metal (minimizar custo) | PuLP direto | `lista/p1/` |
| 2  | Min Z = x₁ - 2x₂ com restrições de desigualdade | Enumeração de pontos extremos + gráfico | `lista/p2/` |
| 3  | Max Z = x₁ + 3x₂ (problema ilimitado) | Resolução gráfica + PuLP | `lista/p3/` |
| 4  | Duas fábricas de papel - minimizar custo de produção | PuLP + gráfico | `lista/p4/` |
| 5  | Max Z = 3x₁ + 5x₂ - forma padrão e soluções básicas | Enumeração de todas as bases | `lista/p5/` |
| 6a | Max Z = 4x₁ + 3x₂ + 6x₃ | Simplex tabular manual | `lista/p6/p6a-simplex.py` |
| 6b | Min Z = -x₁ + x₂ - 2x₃ | Simplex tabular (conversão Min→Max) | `lista/p6/p6b-simplex.py` |
| 7  | Min z = x₁ - 8x₂ com restrições ≥ | Método do M Grande (Big-M) | `lista/p7/` |
| 8  | Max z = 4x₁ + 5x₂ - 3x₃ com igualdade e ≥ | Método das Duas Fases | `lista/p8/` |
| 9  | Min z = x₁ + 3x₂ - x₃ (problema infactível) | Big-M + PuLP | `lista/p9/` |
| 10 | Produção e transporte de computadores (SP, Recife, Salvador, POA, Manaus) | Fluxo de custo mínimo (PuLP) | `lista/p10/` |

### Extra

| Descrição | Arquivo |
|-----------|---------|
| Problema da dieta (minimizar custo de merenda) | `lista/extra/p1-dietaproblema/` |

## Como executar

```bash
# Executar um exercício específico
uv run python lista/p2/p2-pl-grafico.py

# Os exercícios com gráfico geram imagens .png na respectiva pasta
```
