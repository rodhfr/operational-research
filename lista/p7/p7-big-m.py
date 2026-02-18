"""
Exercício 7 - Método do M Grande (Big-M)

Min z = x1 - 8x2
S.a:
    x1 + x2 >= 1
    -x1 + 6x2 <= 3
    x2 <= 2
    x1, x2 >= 0

Para restrições >= precisamos de variáveis de excesso e artificiais.
Forma padrão:
    x1 + x2 - e1 + a1 = 1       (>= vira -excesso +artificial)
    -x1 + 6x2 + s2 = 3          (<= vira +folga)
    x2 + s3 = 2                  (<= vira +folga)

Min z = x1 - 8x2 + M*a1
"""

import numpy as np
from pulp import LpProblem, LpMinimize, LpVariable, LpStatus, value

print("=" * 60)
print("EXERCÍCIO 7 - Método do M Grande (Big-M)")
print("Min z = x1 - 8x2")
print("=" * 60)

M = 1000  # valor grande para M

print(f"""
Forma com variáveis artificiais (M = {M}):

Min z = x1 - 8x2 + 0e1 + 0s2 + 0s3 + M*a1

    x1 + x2 - e1 + a1 = 1       (R1: >=)
    -x1 + 6x2 + s2 = 3          (R2: <=)
    x2 + s3 = 2                  (R3: <=)

Base inicial: {{a1, s2, s3}}
""")

# Variáveis: [x1, x2, e1, s2, s3, a1 | b]
#              0    1   2   3   4   5
var_names = ["x1", "x2", "e1", "s2", "s3", "a1"]
n_vars = 6
n_constraints = 3

# Tableau (para minimização, linha Z = coefs originais)
# Para simplex de min: entrante = maior coef positivo na linha Z
# Ou convertemos para max: Max -z = -x1 + 8x2 - M*a1
tableau = np.array([
    [ 1,  1, -1, 0, 0, 1,  1],   # a1
    [-1,  6,  0, 1, 0, 0,  3],   # s2
    [ 0,  1,  0, 0, 1, 0,  2],   # s3
    [ 1, -8,  0, 0, 0, M,  0],   # z (min)
], dtype=float)

base = ["a1", "s2", "s3"]

# Ajustar linha Z para eliminar variável artificial da base
# z - M*a1 = 0 → substituir a1 pela expressão da R1
# a1 = 1 - x1 - x2 + e1
# z = x1 - 8x2 + M(1 - x1 - x2 + e1) = x1 - 8x2 + M - Mx1 - Mx2 + Me1
# z - (1-M)x1 + (8+M)x2 - Me1 = M
tableau[3, :] -= M * tableau[0, :]

iteration = 0
while True:
    print(f"ITERAÇÃO {iteration} - Base: {{{', '.join(base)}}}")
    print("-" * 75)

    header = "     " + "  ".join(f"{v:>9}" for v in var_names) + "  |      b"
    print(header)
    for i in range(n_constraints):
        row_str = f"{base[i]:>4} " + "  ".join(f"{tableau[i,j]:9.3f}" for j in range(n_vars)) + f"  | {tableau[i, n_vars]:9.3f}"
        print(row_str)
    z_str = f"   z " + "  ".join(f"{tableau[n_constraints,j]:9.3f}" for j in range(n_vars)) + f"  | {tableau[n_constraints, n_vars]:9.3f}"
    print(z_str)

    # Para minimização: procurar o coef mais negativo na linha z
    min_coef = min(tableau[n_constraints, :n_vars])
    if min_coef >= -1e-10:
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

    leaving = np.argmin(ratios)
    print(f"Variável saindo: {base[leaving]} (razão = {ratios[leaving]:.3f})")

    pivot = tableau[leaving, entering]
    tableau[leaving, :] /= pivot
    for i in range(n_constraints + 1):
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
for v in ["x1", "x2"]:
    print(f"  {v} = {sol[v]:.4f}")
# Na convenção usada, o RHS da linha z armazena -z (negativo do objetivo)
z_star = -tableau[n_constraints, n_vars]
print(f"  z* = {z_star:.4f}")

if sol["a1"] > 1e-6:
    print("\n  AVISO: Variável artificial na base com valor > 0 → problema INFACTÍVEL!")
else:
    print("\n  Variável artificial = 0 → solução viável confirmada.")

# ── Verificação com PuLP ────────────────────────────────────────────────
prob = LpProblem("Ex7", LpMinimize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
prob += x1 - 8 * x2
prob += x1 + x2 >= 1
prob += -x1 + 6 * x2 <= 3
prob += x2 <= 2
prob.solve()
print(f"\nVerificação PuLP: x1={value(x1)}, x2={value(x2)}, z={value(prob.objective)}")
