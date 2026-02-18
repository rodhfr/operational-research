"""
Exercício 6a - Método Simplex

Max Z = 4x1 + 3x2 + 6x3
S.a:
    3x1 + x2 + 3x3 <= 30
    2x1 + 2x2 + 3x3 <= 6
    x1, x2, x3 >= 0
"""

import numpy as np
from pulp import LpProblem, LpMaximize, LpVariable, LpStatus, value

print("=" * 60)
print("EXERCÍCIO 6a - Método Simplex")
print("Max Z = 4x1 + 3x2 + 6x3")
print("=" * 60)

# ── Forma Padrão ─────────────────────────────────────────────────────────
print("""
Forma Padrão:
    Max Z = 4x1 + 3x2 + 6x3 + 0s1 + 0s2
    3x1 + x2 + 3x3 + s1 = 30
    2x1 + 2x2 + 3x3 + s2 = 6
    x1, x2, x3, s1, s2 >= 0
""")

# ── Simplex manual (tabular) ────────────────────────────────────────────
print("ITERAÇÃO 0 - Base inicial: {s1, s2}")
print("-" * 60)

# Tableau: [x1, x2, x3, s1, s2 | b]
tableau = np.array([
    [3,  1, 3, 1, 0, 30],   # s1
    [2,  2, 3, 0, 1,  6],   # s2
    [-4, -3, -6, 0, 0, 0],   # Z (linha objetivo, coefs negativos)
], dtype=float)

base = ["s1", "s2"]
var_names = ["x1", "x2", "x3", "s1", "s2"]

iteration = 0
while True:
    # Imprimir tableau
    header = "     " + "  ".join(f"{v:>8}" for v in var_names) + "  |    b"
    print(header)
    for i in range(len(base)):
        row_str = f"{base[i]:>4} " + "  ".join(f"{tableau[i,j]:8.3f}" for j in range(5)) + f"  | {tableau[i,5]:8.3f}"
        print(row_str)
    z_str = f"   Z " + "  ".join(f"{tableau[2,j]:8.3f}" for j in range(5)) + f"  | {tableau[2,5]:8.3f}"
    print(z_str)

    # Verificar otimalidade (todos os coefs da linha Z >= 0)
    if all(tableau[2, j] >= -1e-10 for j in range(5)):
        print("\nTodos os coeficientes da linha Z são >= 0. SOLUÇÃO ÓTIMA!")
        break

    # Variável entrante: menor coef negativo na linha Z
    entering = np.argmin(tableau[2, :5])
    print(f"\nVariável entrante: {var_names[entering]} (coef = {tableau[2, entering]:.3f})")

    # Razão mínima
    ratios = []
    for i in range(len(base)):
        if tableau[i, entering] > 1e-10:
            ratios.append(tableau[i, 5] / tableau[i, entering])
        else:
            ratios.append(float("inf"))
    leaving = np.argmin(ratios)
    print(f"Variável saindo: {base[leaving]} (razão mínima = {ratios[leaving]:.3f})")

    # Pivotear
    pivot = tableau[leaving, entering]
    tableau[leaving, :] /= pivot
    for i in range(3):
        if i != leaving:
            tableau[i, :] -= tableau[i, entering] * tableau[leaving, :]

    base[leaving] = var_names[entering]
    iteration += 1
    print(f"\nITERAÇÃO {iteration} - Base: {{{', '.join(base)}}}")
    print("-" * 60)

# Solução
print(f"\nSolução ótima:")
sol = {v: 0.0 for v in var_names}
for i, v in enumerate(base):
    sol[v] = tableau[i, 5]
for v in var_names[:3]:
    print(f"  {v} = {sol[v]:.4f}")
print(f"  Z* = {tableau[2, 5]:.4f}")

# ── Verificação com PuLP ────────────────────────────────────────────────
prob = LpProblem("Ex6a", LpMaximize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
x3 = LpVariable("x3", lowBound=0)
prob += 4 * x1 + 3 * x2 + 6 * x3
prob += 3 * x1 + x2 + 3 * x3 <= 30
prob += 2 * x1 + 2 * x2 + 3 * x3 <= 6
prob.solve()
print(f"\nVerificação PuLP: x1={value(x1)}, x2={value(x2)}, x3={value(x3)}, Z={value(prob.objective)}")
