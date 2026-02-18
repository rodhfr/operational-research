"""
Exercício 9 - Resolva pelo método de sua preferência

Min z = x1 + 3x2 - x3
S.a:
    2x1 + x2 + x3 >= 3
    -x1 + x2 >= 2
    -x1 + 5x2 + x3 <= 4
    x1, x2, x3 >= 0

Método escolhido: Big-M (M grande) + verificação com PuLP
"""

import numpy as np
from pulp import LpProblem, LpMinimize, LpVariable, LpStatus, value

print("=" * 65)
print("EXERCÍCIO 9 - Min z = x1 + 3x2 - x3")
print("Método: Big-M")
print("=" * 65)

print("""
Forma aumentada:
    2x1 + x2 + x3 - e1 + a1 = 3         (>= → -excesso +artificial)
    -x1 + x2 - e2 + a2 = 2              (>= → -excesso +artificial)
    -x1 + 5x2 + x3 + s3 = 4            (<= → +folga)

Min z = x1 + 3x2 - x3 + M*a1 + M*a2
""")

M = 1000
# Variáveis: [x1, x2, x3, e1, e2, s3, a1, a2 | b]
#              0    1   2   3   4   5   6   7
var_names = ["x1", "x2", "x3", "e1", "e2", "s3", "a1", "a2"]
n_vars = 8
n_c = 3

tableau = np.array([
    [ 2,  1,  1, -1,  0, 0, 1, 0, 3],   # a1
    [-1,  1,  0,  0, -1, 0, 0, 1, 2],   # a2
    [-1,  5,  1,  0,  0, 1, 0, 0, 4],   # s3
    [ 1,  3, -1,  0,  0, 0, M, M, 0],   # z (min)
], dtype=float)

base = ["a1", "a2", "s3"]

# Eliminar artificiais da linha z
for i in range(n_c):
    if base[i] in ["a1", "a2"]:
        tableau[3, :] -= M * tableau[i, :]

iteration = 0
while True:
    print(f"Iteração {iteration} - Base: {{{', '.join(base)}}}")
    print("-" * 80)
    header = "     " + "  ".join(f"{v:>9}" for v in var_names) + "  |        b"
    print(header)
    for i in range(n_c):
        row_str = f"{base[i]:>4} " + "  ".join(f"{tableau[i,j]:9.2f}" for j in range(n_vars)) + f"  | {tableau[i, n_vars]:9.2f}"
        print(row_str)
    z_str = f"   z " + "  ".join(f"{tableau[n_c,j]:9.2f}" for j in range(n_vars)) + f"  | {tableau[n_c, n_vars]:9.2f}"
    print(z_str)

    min_coef = min(tableau[n_c, :n_vars])
    if min_coef >= -1e-10:
        print("\nSOLUÇÃO ÓTIMA encontrada!")
        break

    entering = np.argmin(tableau[n_c, :n_vars])
    print(f"  Entrante: {var_names[entering]}")

    ratios = []
    for i in range(n_c):
        if tableau[i, entering] > 1e-10:
            ratios.append(tableau[i, n_vars] / tableau[i, entering])
        else:
            ratios.append(float("inf"))

    if all(r == float("inf") for r in ratios):
        print("  Problema ILIMITADO!")
        break

    leaving = np.argmin(ratios)
    print(f"  Saindo: {base[leaving]} (razão = {ratios[leaving]:.3f})")

    pivot = tableau[leaving, entering]
    tableau[leaving, :] /= pivot
    for i in range(n_c + 1):
        if i != leaving:
            tableau[i, :] -= tableau[i, entering] * tableau[leaving, :]

    base[leaving] = var_names[entering]
    iteration += 1
    print()

# Solução
sol = {v: 0.0 for v in var_names}
for i, v in enumerate(base):
    sol[v] = tableau[i, n_vars]

print(f"\nSolução ótima:")
for v in ["x1", "x2", "x3"]:
    print(f"  {v} = {sol[v]:.4f}")
z_star = tableau[n_c, n_vars]
print(f"  z* = {z_star:.4f}")

if sol.get("a1", 0) > 1e-6 or sol.get("a2", 0) > 1e-6:
    print("\n  AVISO: Variáveis artificiais na base → problema INFACTÍVEL!")

# ── Verificação com PuLP ────────────────────────────────────────────────
prob = LpProblem("Ex9", LpMinimize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
x3 = LpVariable("x3", lowBound=0)
prob += x1 + 3 * x2 - x3
prob += 2 * x1 + x2 + x3 >= 3
prob += -x1 + x2 >= 2
prob += -x1 + 5 * x2 + x3 <= 4
prob.solve()

print(f"\nVerificação PuLP:")
print(f"  Status: {LpStatus[prob.status]}")
if prob.status == 1:
    print(f"  x1={value(x1)}, x2={value(x2)}, x3={value(x3)}")
    print(f"  z={value(prob.objective)}")
