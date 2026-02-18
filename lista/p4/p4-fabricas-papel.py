"""
Exercício 4 - Duas Fábricas de Papel

Duas fábricas produzem 3 tipos de papel.
Contrato: 16t papel fino, 6t papel médio, 28t papel grosso.
Fábrica 1: custo R$5000/dia → produz 8t fino, 1t médio, 2t grosso
Fábrica 2: custo R$10000/dia → produz 2t fino, 1t médio, 7t grosso

Min custo total = 5000*x1 + 10000*x2
S.a:
    8x1 + 2x2 >= 16   (papel fino)
    x1 + x2 >= 6      (papel médio)
    2x1 + 7x2 >= 28   (papel grosso)
    x1, x2 >= 0
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from itertools import combinations
from pulp import LpProblem, LpMinimize, LpVariable, LpStatus, value

# ── Resolução com PuLP ───────────────────────────────────────────────────
prob = LpProblem("Fabricas_de_Papel", LpMinimize)

x1 = LpVariable("dias_fabrica1", lowBound=0)
x2 = LpVariable("dias_fabrica2", lowBound=0)

prob += 5000 * x1 + 10000 * x2, "Custo_Total"

prob += 8 * x1 + 2 * x2 >= 16, "Papel_fino"
prob += x1 + x2 >= 6, "Papel_medio"
prob += 2 * x1 + 7 * x2 >= 28, "Papel_grosso"

prob.writeLP("lista/p4/p4-fabricas-papel.lp")
prob.solve()

print("=" * 50)
print("EXERCÍCIO 4 - Fábricas de Papel")
print("=" * 50)
print(f"Status: {LpStatus[prob.status]}")
print(f"Dias Fábrica 1: {value(x1):.4f}")
print(f"Dias Fábrica 2: {value(x2):.4f}")
print(f"Custo Total: R$ {value(prob.objective):.2f}")

# Verificação
d1, d2 = value(x1), value(x2)
print(f"\nVerificação:")
print(f"  Papel fino:   {8*d1 + 2*d2:.1f}t >= 16t")
print(f"  Papel médio:  {d1 + d2:.1f}t >= 6t")
print(f"  Papel grosso: {2*d1 + 7*d2:.1f}t >= 28t")

# ── Resolução Gráfica ────────────────────────────────────────────────────
fig, ax = plt.subplots(1, 1, figsize=(8, 8))
x = np.linspace(0, 15, 400)

# Restrições como retas
y_fino = (16 - 8 * x) / 2
y_medio = 6 - x
y_grosso = (28 - 2 * x) / 7

ax.plot(x, y_fino, "r-", label=r"$8x_1 + 2x_2 = 16$ (fino)")
ax.plot(x, y_medio, "b-", label=r"$x_1 + x_2 = 6$ (médio)")
ax.plot(x, y_grosso, "g-", label=r"$2x_1 + 7x_2 = 28$ (grosso)")

# Encontrar e plotar vértices
A_lines = [
    ([8, 2], 16),
    ([1, 1], 6),
    ([2, 7], 28),
    ([1, 0], 0),
    ([0, 1], 0),
]


def intersect(l1, l2):
    A = np.array([l1[0], l2[0]], dtype=float)
    B = np.array([l1[1], l2[1]], dtype=float)
    if abs(np.linalg.det(A)) < 1e-10:
        return None
    return np.linalg.solve(A, B)


def is_feasible(pt, tol=1e-6):
    x1, x2 = pt
    return (
        8 * x1 + 2 * x2 >= 16 - tol
        and x1 + x2 >= 6 - tol
        and 2 * x1 + 7 * x2 >= 28 - tol
        and x1 >= -tol
        and x2 >= -tol
    )


vertices = []
for (l1, l2) in combinations(A_lines, 2):
    pt = intersect(l1, l2)
    if pt is not None and is_feasible(pt):
        vertices.append(tuple(np.round(pt, 6)))

vertices = list(set(vertices))

for v in sorted(vertices):
    z = 5000 * v[0] + 10000 * v[1]
    ax.plot(v[0], v[1], "ko", markersize=7)
    ax.annotate(f"({v[0]:.1f}, {v[1]:.1f})\nR${z:.0f}",
                xy=v, xytext=(v[0] + 0.2, v[1] + 0.2), fontsize=8)

ax.plot(value(x1), value(x2), "r*", markersize=15,
        label=f"Ótimo R${value(prob.objective):.0f}")

ax.set_xlim(-0.5, 15)
ax.set_ylim(-0.5, 10)
ax.set_xlabel(r"$x_1$ (dias Fábrica 1)")
ax.set_ylabel(r"$x_2$ (dias Fábrica 2)")
ax.set_title("Exercício 4 - Fábricas de Papel\nMin Custo = $5000x_1 + 10000x_2$")
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("lista/p4/p4-grafico.png", dpi=150)
plt.show()
