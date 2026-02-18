"""
Exercício 2 - Programação Linear (Resolução Gráfica + Pontos Extremos)

Min Z = x1 - 2*x2
S.a:
    x1 + x2 >= 2
    -x1 + x2 >= 1
    x2 <= 3
    x1, x2 >= 0
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from itertools import combinations

# ── Definição das restrições como retas ──────────────────────────────────
# Cada restrição na forma: a1*x1 + a2*x2 <= ou >= b
# Reescrevendo tudo como inequações:
#   x1 + x2 >= 2   →  x2 >= 2 - x1
#  -x1 + x2 >= 1   →  x2 >= 1 + x1
#   x2 <= 3
#   x1 >= 0, x2 >= 0

# ── Encontrar pontos extremos (vértices) por interseção de retas ─────────
# Retas:
#   R1: x1 + x2 = 2
#   R2: -x1 + x2 = 1
#   R3: x2 = 3
#   R4: x1 = 0
#   R5: x2 = 0  (não será ativo aqui pois x2 >= 1 no mínimo)

A_lines = [
    ([1, 1], 2),    # R1: x1 + x2 = 2
    ([-1, 1], 1),   # R2: -x1 + x2 = 1
    ([0, 1], 3),    # R3: x2 = 3
    ([1, 0], 0),    # R4: x1 = 0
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
        x1 + x2 >= 2 - tol
        and -x1 + x2 >= 1 - tol
        and x2 <= 3 + tol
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
print("EXERCÍCIO 2 - Pontos Extremos e Resolução Gráfica")
print("=" * 50)
print(f"\n{'Vértice':<20} {'Z = x1 - 2x2':<15}")
print("-" * 35)

best_z = float("inf")
best_pt = None
for v in sorted(vertices):
    z = v[0] - 2 * v[1]
    print(f"({v[0]:6.3f}, {v[1]:6.3f})    Z = {z:.3f}")
    if z < best_z:
        best_z = z
        best_pt = v

print(f"\nSolução ótima: x1 = {best_pt[0]:.4f}, x2 = {best_pt[1]:.4f}")
print(f"Z* = {best_z:.4f}")

# ── Gráfico ──────────────────────────────────────────────────────────────
fig, ax = plt.subplots(1, 1, figsize=(8, 8))
x = np.linspace(-0.5, 5, 400)

# Restrições
ax.plot(x, 2 - x, "r-", label=r"$x_1 + x_2 = 2$")
ax.plot(x, 1 + x, "b-", label=r"$-x_1 + x_2 = 1$")
ax.axhline(y=3, color="g", linestyle="-", label=r"$x_2 = 3$")
ax.axvline(x=0, color="grey", linestyle="--", alpha=0.5)
ax.axhline(y=0, color="grey", linestyle="--", alpha=0.5)

# Região viável (preencher)
sorted_verts = sorted(vertices, key=lambda p: np.arctan2(p[1] - np.mean([v[1] for v in vertices]),
                                                           p[0] - np.mean([v[0] for v in vertices])))
polygon = Polygon(sorted_verts, alpha=0.25, color="yellow", label="Região viável")
ax.add_patch(polygon)

# Pontos extremos
for v in vertices:
    z = v[0] - 2 * v[1]
    ax.plot(v[0], v[1], "ko", markersize=7)
    ax.annotate(f"({v[0]:.1f}, {v[1]:.1f})\nZ={z:.1f}",
                xy=v, xytext=(v[0] + 0.15, v[1] + 0.15), fontsize=9)

# Ponto ótimo
ax.plot(best_pt[0], best_pt[1], "r*", markersize=15, label=f"Ótimo Z={best_z:.2f}")

# Curvas de nível da função objetivo
for c in [-6, -4, -2, 0, 2]:
    ax.plot(x, (c - x) / (-2), "--", alpha=0.3, color="purple")

ax.set_xlim(-0.5, 5)
ax.set_ylim(-0.5, 5)
ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$x_2$")
ax.set_title("Exercício 2 - Resolução Gráfica\nMin Z = $x_1 - 2x_2$")
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
ax.set_aspect("equal")
plt.tight_layout()
plt.savefig("lista/p2/p2-grafico.png", dpi=150)
plt.show()
print("\nGráfico salvo em lista/p2/p2-grafico.png")
