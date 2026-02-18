"""
Exercício 5 - Programação Linear: Forma Padrão e Soluções Básicas

Max Z = 3x1 + 5x2
S.a:
    x1 <= 4
    x2 <= 6
    3x1 + 2x2 <= 18
    x1, x2 >= 0

a) Desenhe a região viável no espaço (x1, x2).
b) Reescreva o problema na forma padrão (só com igualdades).
c) Indique uma solução básica viável ótima.
d) Indique uma solução básica viável não-ótima.
e) Indique duas soluções básicas inviáveis.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from itertools import combinations
from pulp import LpProblem, LpMaximize, LpVariable, LpStatus, value

# ── b) Forma Padrão ─────────────────────────────────────────────────────
print("=" * 60)
print("EXERCÍCIO 5 - Forma Padrão e Soluções Básicas")
print("=" * 60)

print("""
b) Forma Padrão (com variáveis de folga s1, s2, s3):

   Max Z = 3x1 + 5x2

   x1 + s1 = 4
   x2 + s2 = 6
   3x1 + 2x2 + s3 = 18
   x1, x2, s1, s2, s3 >= 0

   5 variáveis, 3 equações → base tem 3 variáveis
   C(5,3) = 10 soluções básicas possíveis
""")

# ── Enumerar TODAS as soluções básicas ──────────────────────────────────
# Sistema: Ax = b onde A é a matriz de coeficientes
# Variáveis: [x1, x2, s1, s2, s3]
A = np.array([
    [1, 0, 1, 0, 0],  # x1 + s1 = 4
    [0, 1, 0, 1, 0],  # x2 + s2 = 6
    [3, 2, 0, 0, 1],  # 3x1 + 2x2 + s3 = 18
])
b = np.array([4, 6, 18])
var_names = ["x1", "x2", "s1", "s2", "s3"]
n_vars = 5

print("Todas as soluções básicas:")
print("-" * 70)
print(f"{'Base':<25} {'Solução':<35} {'Z':>6} {'Viável?'}")
print("-" * 70)

solutions = []
for combo in combinations(range(n_vars), 3):
    B = A[:, combo]
    if abs(np.linalg.det(B)) < 1e-10:
        continue
    x_B = np.linalg.solve(B, b)
    x_full = np.zeros(n_vars)
    for i, idx in enumerate(combo):
        x_full[idx] = x_B[i]

    feasible = all(x_full[i] >= -1e-6 for i in range(n_vars))
    z = 3 * x_full[0] + 5 * x_full[1]

    base_names = [var_names[i] for i in combo]
    sol_str = ", ".join(f"{var_names[i]}={x_full[i]:.2f}" for i in range(n_vars))

    status = "SIM" if feasible else "NÃO"
    solutions.append((combo, x_full.copy(), z, feasible))
    print(f"{str(base_names):<25} {sol_str:<35} {z:>6.2f}  {status}")

# ── c) Solução básica viável ÓTIMA ──────────────────────────────────────
feasible_sols = [(c, x, z, f) for c, x, z, f in solutions if f]
optimal = max(feasible_sols, key=lambda s: s[2])
print(f"\nc) Solução básica viável ÓTIMA:")
print(f"   Base: {[var_names[i] for i in optimal[0]]}")
print(f"   x1={optimal[1][0]:.2f}, x2={optimal[1][1]:.2f}")
print(f"   Z* = {optimal[2]:.2f}")

# ── d) Solução básica viável NÃO-ÓTIMA ─────────────────────────────────
non_optimal = [s for s in feasible_sols if s[2] < optimal[2]]
if non_optimal:
    ex = non_optimal[0]
    print(f"\nd) Solução básica viável NÃO-ÓTIMA:")
    print(f"   Base: {[var_names[i] for i in ex[0]]}")
    print(f"   x1={ex[1][0]:.2f}, x2={ex[1][1]:.2f}")
    print(f"   Z = {ex[2]:.2f}")

# ── e) Duas soluções básicas INVIÁVEIS ──────────────────────────────────
infeasible_sols = [(c, x, z, f) for c, x, z, f in solutions if not f]
print(f"\ne) Soluções básicas INVIÁVEIS:")
for i, ex in enumerate(infeasible_sols[:2]):
    print(f"   {i+1}) Base: {[var_names[j] for j in ex[0]]}")
    sol_str = ", ".join(f"{var_names[j]}={ex[1][j]:.2f}" for j in range(n_vars))
    print(f"      {sol_str}")
    neg_vars = [var_names[j] for j in range(n_vars) if ex[1][j] < -1e-6]
    print(f"      Inviável porque {neg_vars} < 0")

# ── Verificação com PuLP ────────────────────────────────────────────────
prob = LpProblem("Exercicio_5", LpMaximize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)
prob += 3 * x1 + 5 * x2
prob += x1 <= 4
prob += x2 <= 6
prob += 3 * x1 + 2 * x2 <= 18
prob.solve()
print(f"\nVerificação PuLP: x1={value(x1)}, x2={value(x2)}, Z={value(prob.objective)}")

# ── a) Gráfico ──────────────────────────────────────────────────────────
fig, ax = plt.subplots(1, 1, figsize=(8, 8))
x = np.linspace(-0.5, 8, 400)

ax.axvline(x=4, color="r", linestyle="-", label=r"$x_1 = 4$")
ax.axhline(y=6, color="b", linestyle="-", label=r"$x_2 = 6$")
ax.plot(x, (18 - 3 * x) / 2, "g-", label=r"$3x_1 + 2x_2 = 18$")

# Região viável
feas_verts = [(s[1][0], s[1][1]) for s in feasible_sols]
center = np.mean(feas_verts, axis=0)
sorted_verts = sorted(feas_verts, key=lambda p: np.arctan2(p[1] - center[1], p[0] - center[0]))
polygon = Polygon(sorted_verts, alpha=0.25, color="yellow", label="Região viável")
ax.add_patch(polygon)

for v in feas_verts:
    z = 3 * v[0] + 5 * v[1]
    ax.plot(v[0], v[1], "ko", markersize=6)
    ax.annotate(f"({v[0]:.1f},{v[1]:.1f})\nZ={z:.0f}",
                xy=v, xytext=(v[0] + 0.15, v[1] + 0.15), fontsize=8)

ax.plot(optimal[1][0], optimal[1][1], "r*", markersize=15,
        label=f"Ótimo Z={optimal[2]:.0f}")

ax.set_xlim(-0.5, 8)
ax.set_ylim(-0.5, 10)
ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$x_2$")
ax.set_title("Exercício 5 - Max Z = $3x_1 + 5x_2$\nRegião Viável e Soluções Básicas")
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("lista/p5/p5-grafico.png", dpi=150)
plt.show()
