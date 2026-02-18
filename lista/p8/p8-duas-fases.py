"""
Exercício 8 - Método das Duas Fases

Max z = 4x1 + 5x2 - 3x3
S.a:
    x1 + x2 + x3 = 10       (igualdade → artificial a1)
    x1 - x2 >= 1             (>= → excesso e1 + artificial a2)
    x1 + 3x2 + x3 <= 14     (<= → folga s3)
    x1, x2, x3 >= 0

Fase 1: Min w = a1 + a2
Fase 2: Max z = 4x1 + 5x2 - 3x3 (usando base viável da Fase 1)
"""

import numpy as np
from pulp import LpProblem, LpMaximize, LpVariable, LpStatus, value

print("=" * 65)
print("EXERCÍCIO 8 - Método das Duas Fases")
print("Max z = 4x1 + 5x2 - 3x3")
print("=" * 65)

print("""
Forma aumentada:
    x1 + x2 + x3 + a1 = 10              (= → artificial)
    x1 - x2 - e2 + a2 = 1               (>= → excesso + artificial)
    x1 + 3x2 + x3 + s3 = 14             (<= → folga)

Variáveis: x1, x2, x3, e2, s3, a1, a2
""")

# Variáveis: [x1, x2, x3, e2, s3, a1, a2 | b]
#              0    1   2   3   4   5   6
var_names = ["x1", "x2", "x3", "e2", "s3", "a1", "a2"]
n_vars = 7
n_c = 3
art_cols = [5, 6]  # colunas das artificiais

# ══════════════════════════════════════════════════════════════════════════
# FASE 1: Min w = a1 + a2
# ══════════════════════════════════════════════════════════════════════════
print("=" * 65)
print("FASE 1: Min w = a1 + a2")
print("=" * 65)

tableau = np.array([
    [1,  1,  1,  0, 0, 1, 0, 10],   # a1
    [1, -1,  0, -1, 0, 0, 1,  1],   # a2
    [1,  3,  1,  0, 1, 0, 0, 14],   # s3
    [0,  0,  0,  0, 0, 1, 1,  0],   # w (min w = a1 + a2)
], dtype=float)

base = ["a1", "a2", "s3"]

# Eliminar artificiais da linha w
for i in range(n_c):
    if base[i] in ["a1", "a2"]:
        tableau[3, :] -= tableau[i, :]

iteration = 0
while True:
    print(f"\nIteração {iteration} - Base: {{{', '.join(base)}}}")
    print("-" * 75)
    header = "     " + "  ".join(f"{v:>8}" for v in var_names) + "  |      b"
    print(header)
    for i in range(n_c):
        row_str = f"{base[i]:>4} " + "  ".join(f"{tableau[i,j]:8.3f}" for j in range(n_vars)) + f"  | {tableau[i, n_vars]:8.3f}"
        print(row_str)
    w_str = f"   w " + "  ".join(f"{tableau[n_c,j]:8.3f}" for j in range(n_vars)) + f"  | {tableau[n_c, n_vars]:8.3f}"
    print(w_str)

    min_coef = min(tableau[n_c, :n_vars])
    if min_coef >= -1e-10:
        break

    entering = np.argmin(tableau[n_c, :n_vars])
    print(f"  Entrante: {var_names[entering]}")

    ratios = []
    for i in range(n_c):
        if tableau[i, entering] > 1e-10:
            ratios.append(tableau[i, n_vars] / tableau[i, entering])
        else:
            ratios.append(float("inf"))
    leaving = np.argmin(ratios)
    print(f"  Saindo: {base[leaving]} (razão = {ratios[leaving]:.3f})")

    pivot = tableau[leaving, entering]
    tableau[leaving, :] /= pivot
    for i in range(n_c + 1):
        if i != leaving:
            tableau[i, :] -= tableau[i, entering] * tableau[leaving, :]

    base[leaving] = var_names[entering]
    iteration += 1

w_star = tableau[n_c, n_vars]
print(f"\nFase 1 concluída. w* = {w_star:.6f}")

if abs(w_star) > 1e-6:
    print("w* != 0 → Problema INFACTÍVEL!")
    exit()
else:
    print("w* = 0 → Solução viável básica encontrada. Prosseguindo para Fase 2.")

# ══════════════════════════════════════════════════════════════════════════
# FASE 2: Max z = 4x1 + 5x2 - 3x3
# ══════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 65)
print("FASE 2: Max z = 4x1 + 5x2 - 3x3")
print("=" * 65)

# Remover colunas artificiais e substituir linha objetivo
# Novas variáveis: [x1, x2, x3, e2, s3 | b]
new_var_names = ["x1", "x2", "x3", "e2", "s3"]
keep_cols = [0, 1, 2, 3, 4, 7]  # índices originais a manter + b
n_new = 5

tableau2 = np.zeros((n_c + 1, n_new + 1))
for i in range(n_c):
    for j_new, j_old in enumerate(keep_cols):
        tableau2[i, j_new] = tableau[i, j_old]

# Nova linha Z: Max z = 4x1 + 5x2 - 3x3 → coefs: [-4, -5, 3, 0, 0]
tableau2[n_c, :] = [-4, -5, 3, 0, 0, 0]

# Eliminar variáveis básicas da linha Z
for i in range(n_c):
    col = new_var_names.index(base[i]) if base[i] in new_var_names else -1
    if col >= 0 and abs(tableau2[n_c, col]) > 1e-10:
        tableau2[n_c, :] -= tableau2[n_c, col] * tableau2[i, :]

iteration = 0
while True:
    print(f"\nIteração {iteration} - Base: {{{', '.join(base)}}}")
    print("-" * 65)
    header = "     " + "  ".join(f"{v:>8}" for v in new_var_names) + "  |      b"
    print(header)
    for i in range(n_c):
        row_str = f"{base[i]:>4} " + "  ".join(f"{tableau2[i,j]:8.3f}" for j in range(n_new)) + f"  | {tableau2[i, n_new]:8.3f}"
        print(row_str)
    z_str = f"   z " + "  ".join(f"{tableau2[n_c,j]:8.3f}" for j in range(n_new)) + f"  | {tableau2[n_c, n_new]:8.3f}"
    print(z_str)

    if all(tableau2[n_c, j] >= -1e-10 for j in range(n_new)):
        print("\nSOLUÇÃO ÓTIMA da Fase 2!")
        break

    entering = np.argmin(tableau2[n_c, :n_new])
    print(f"  Entrante: {new_var_names[entering]}")

    ratios = []
    for i in range(n_c):
        if tableau2[i, entering] > 1e-10:
            ratios.append(tableau2[i, n_new] / tableau2[i, entering])
        else:
            ratios.append(float("inf"))

    if all(r == float("inf") for r in ratios):
        print("Problema ILIMITADO!")
        break

    leaving = np.argmin(ratios)
    print(f"  Saindo: {base[leaving]} (razão = {ratios[leaving]:.3f})")

    pivot = tableau2[leaving, entering]
    tableau2[leaving, :] /= pivot
    for i in range(n_c + 1):
        if i != leaving:
            tableau2[i, :] -= tableau2[i, entering] * tableau2[leaving, :]

    base[leaving] = new_var_names[entering]
    iteration += 1

# Solução final
sol = {v: 0.0 for v in new_var_names}
for i, v in enumerate(base):
    sol[v] = tableau2[i, n_new]

print(f"\nSolução ótima:")
for v in ["x1", "x2", "x3"]:
    print(f"  {v} = {sol[v]:.4f}")
print(f"  z* = {tableau2[n_c, n_new]:.4f}")

# ── Verificação com PuLP ────────────────────────────────────────────────
prob = LpProblem("Ex8", LpMaximize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
x3 = LpVariable("x3", lowBound=0)
prob += 4 * x1 + 5 * x2 - 3 * x3
prob += x1 + x2 + x3 == 10
prob += x1 - x2 >= 1
prob += x1 + 3 * x2 + x3 <= 14
prob.solve()
print(f"\nVerificação PuLP: x1={value(x1)}, x2={value(x2)}, x3={value(x3)}, z={value(prob.objective)}")
