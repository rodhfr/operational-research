"""
Exercício 3 - Programação Linear

Max Z = x1 + 3*x2
S.a:
    x1 - 2*x2 <= 4
    -x1 + x2 <= 3
    x1, x2 >= 0
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from itertools import combinations

A_lines = [
    ([1, -2], 4),   # x1 - 2x2 = 4
    ([-1, 1], 3),   # -x1 + x2 = 3
    ([1, 0], 0),    # x1 = 0
    ([0, 1], 0),    # x2 = 0
]


def intersect(line1, line2):
    (a, b) = line1
    (c, d) = line2
    A = np.array([a, c], dtype=float)
    B = np.array([b, d], dtype=float)
    if abs(np.linalg.det(A)) < 1e-10:
        return None
    return np.linalg.solve(A, B)


def is_feasible(pt, tol=1e-6):
    x1, x2 = pt
    return (
        x1 - 2 * x2 <= 4 + tol
        and -x1 + x2 <= 3 + tol
        and x1 >= -tol
        and x2 >= -tol
    )


vertices = []
for (l1, l2) in combinations(A_lines, 2):
    pt = intersect(l1, l2)
    if pt is not None and is_feasible(pt):
        vertices.append(tuple(np.round(pt, 6)))

vertices = list(set(vertices))

print("=" * 50)
print("EXERCÍCIO 3 - Max Z = x1 + 3x2")
print("=" * 50)

# Verificar se o problema é ilimitado
# As restrições x1 - 2x2 <= 4 e -x1 + x2 <= 3 com x1, x2 >= 0
# Somando: -x2 <= 7 → x2 >= -7 (sempre satisfeita)
# Note que x2 pode crescer indefinidamente se x1 cresce junto
# -x1 + x2 <= 3 → x2 <= x1 + 3
# x1 - 2x2 <= 4 → x1 <= 2x2 + 4
# Se x2 → ∞, x1 pode ser x2-3 → ∞, e Z = x1 + 3x2 → ∞

# Verificar com PuLP
from pulp import LpProblem, LpMaximize, LpVariable, lpSum, LpStatus, value

prob = LpProblem("Exercicio_3", LpMaximize)
x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)

prob += x1 + 3 * x2, "Z"
prob += x1 - 2 * x2 <= 4, "R1"
prob += -x1 + x2 <= 3, "R2"

prob.solve()
status = LpStatus[prob.status]
print(f"\nStatus do solver: {status}")

if status == "Unbounded":
    print("\nO problema é ILIMITADO (unbounded).")
    print("A função objetivo Z = x1 + 3x2 pode crescer indefinidamente.")
    print("Não existe solução ótima finita.")
else:
    print(f"x1 = {value(x1)}, x2 = {value(x2)}")
    print(f"Z* = {value(prob.objective)}")

print(f"\nVértices encontrados da região viável:")
print(f"{'Vértice':<25} {'Z = x1 + 3x2':<15}")
print("-" * 40)
for v in sorted(vertices):
    z = v[0] + 3 * v[1]
    print(f"({v[0]:7.3f}, {v[1]:7.3f})     Z = {z:.3f}")

# ── Gráfico ──────────────────────────────────────────────────────────────
fig, ax = plt.subplots(1, 1, figsize=(8, 8))
x = np.linspace(-1, 15, 400)

ax.plot(x, (x - 4) / 2, "r-", label=r"$x_1 - 2x_2 = 4$")
ax.plot(x, x + 3, "b-", label=r"$-x_1 + x_2 = 3$")
ax.axvline(x=0, color="grey", linestyle="--", alpha=0.5)
ax.axhline(y=0, color="grey", linestyle="--", alpha=0.5)

# Região viável (sombreamento parcial, é ilimitada)
xx = np.linspace(0, 12, 300)
y_upper = xx + 3
y_lower = np.maximum((xx - 4) / 2, 0)
ax.fill_between(xx, y_lower, y_upper, alpha=0.2, color="yellow",
                where=y_upper >= y_lower, label="Região viável (ilimitada)")

for v in sorted(vertices):
    z = v[0] + 3 * v[1]
    ax.plot(v[0], v[1], "ko", markersize=7)
    ax.annotate(f"({v[0]:.1f}, {v[1]:.1f})\nZ={z:.1f}",
                xy=v, xytext=(v[0] + 0.3, v[1] - 0.5), fontsize=9)

# Direção de crescimento
ax.annotate("Z → ∞", xy=(8, 10), fontsize=14, color="red",
            arrowprops=dict(arrowstyle="->", color="red"),
            xytext=(5, 7))

ax.set_xlim(-1, 15)
ax.set_ylim(-1, 12)
ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$x_2$")
ax.set_title("Exercício 3 - Max Z = $x_1 + 3x_2$ (ILIMITADO)")
ax.legend(loc="upper left")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("lista/p3/p3-grafico.png", dpi=150)
plt.show()
print("\nGráfico salvo em lista/p3/p3-grafico.png")
