"""
Exercício 6b - Método Simplex

Min Z = -x1 + x2 - 2x3
S.a:
    x1 + 2x2 - x3 <= 20
    -x1 + 4x2 + 5x3 <= 5
    x3 <= 6
    x1, x2, x3 >= 0

Nota: Min Z = -x1 + x2 - 2x3 é equivalente a Max W = x1 - x2 + 2x3
"""

import numpy as np
from pulp import LpProblem, LpMinimize, LpVariable, LpStatus, value

print("=" * 60)
print("EXERCÍCIO 6b - Método Simplex")
print("Min Z = -x1 + x2 - 2x3")
print("=" * 60)

print("""
Convertendo para Max: Max W = x1 - x2 + 2x3 (W = -Z)

Forma Padrão:
    Max W = x1 - x2 + 2x3 + 0s1 + 0s2 + 0s3
    x1 + 2x2 - x3 + s1 = 20
    -x1 + 4x2 + 5x3 + s2 = 5
    x3 + s3 = 6
    Todas variáveis >= 0
""")

# ── Simplex manual ───────────────────────────────────────────────────────
# Tableau: [x1, x2, x3, s1, s2, s3 | b]
tableau = np.array([
    [ 1,  2, -1, 1, 0, 0, 20],   # s1
    [-1,  4,  5, 0, 1, 0,  5],   # s2
    [ 0,  0,  1, 0, 0, 1,  6],   # s3
    [-1,  1, -2, 0, 0, 0,  0],   # W (coefs negativos para max)
], dtype=float)

base = ["s1", "s2", "s3"]
var_names = ["x1", "x2", "x3", "s1", "s2", "s3"]
n_constraints = 3
n_vars = 6

iteration = 0
while True:
    print(f"ITERAÇÃO {iteration} - Base: {{{', '.join(base)}}}")
    print("-" * 70)

    header = "     " + "  ".join(f"{v:>8}" for v in var_names) + "  |    b"
    print(header)
    for i in range(n_constraints):
        row_str = f"{base[i]:>4} " + "  ".join(f"{tableau[i,j]:8.3f}" for j in range(n_vars)) + f"  | {tableau[i, n_vars]:8.3f}"
        print(row_str)
    z_str = f"   W " + "  ".join(f"{tableau[n_constraints,j]:8.3f}" for j in range(n_vars)) + f"  | {tableau[n_constraints, n_vars]:8.3f}"
    print(z_str)

    if all(tableau[n_constraints, j] >= -1e-10 for j in range(n_vars)):
        print("\nSOLUÇÃO ÓTIMA encontrada!")
        break

    entering = np.argmin(tableau[n_constraints, :n_vars])
    print(f"\nVariável entrante: {var_names[entering]} (coef = {tableau[n_constraints, entering]:.3f})")

    ratios = []
    for i in range(n_constraints):
        if tableau[i, entering] > 1e-10:
            ratios.append(tableau[i, n_vars] / tableau[i, entering])
        else:
            ratios.append(float("inf"))

    if all(r == float("inf") for r in ratios):
        print("Problema ILIMITADO!")
        break

    leaving = np.argmin(ratios)
    print(f"Variável saindo: {base[leaving]} (razão mínima = {ratios[leaving]:.3f})")

    pivot = tableau[leaving, entering]
    tableau[leaving, :] /= pivot
    for i in range(n_constraints + 1):
        if i != leaving:
            tableau[i, :] -= tableau[i, entering] * tableau[leaving, :]

    base[leaving] = var_names[entering]
    iteration += 1
    print()

# Solução
print(f"\nSolução ótima:")
sol = {v: 0.0 for v in var_names}
for i, v in enumerate(base):
    sol[v] = tableau[i, n_vars]
for v in var_names[:3]:
    print(f"  {v} = {sol[v]:.4f}")
w_star = tableau[n_constraints, n_vars]
print(f"  W* = {w_star:.4f} (Max)")
print(f"  Z* = {-w_star:.4f} (Min)")

# ── Verificação com PuLP ────────────────────────────────────────────────
prob = LpProblem("Ex6b", LpMinimize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
x3 = LpVariable("x3", lowBound=0)
prob += -x1 + x2 - 2 * x3
prob += x1 + 2 * x2 - x3 <= 20
prob += -x1 + 4 * x2 + 5 * x3 <= 5
prob += x3 <= 6
prob.solve()
print(f"\nVerificação PuLP: x1={value(x1)}, x2={value(x2)}, x3={value(x3)}, Z={value(prob.objective)}")
