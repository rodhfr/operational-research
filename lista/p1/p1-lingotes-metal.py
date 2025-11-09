from pulp import *


prob = LpProblem("Minimize costs of metal ingots", LpMinimize)

custos = [1.2, 1.8, 0.5, 10, 3.8]
coef_al = [0.10, 0.35, 0, 1, 0]
coef_graf = [0.05, 0.01, 0.005, 0, 0]
coef_sil = [0.04, 0.01, 0.08, 0, 1]

x = {}
for i in range(5):
    x[i] = LpVariable(f"x{i}", lowBound=0)
    
prob += lpSum(custos[i] * x[i] for i in range(5)), "Total Cost"
# Objective function: Minimize cost
# Minimize: 1.2x1 + 1.8x2 + 0.5x3 + 10x4 + 3.8x5

prob += lpSum(x[i] for i in range(5)) == 1000, "Total weight"
# x1 + x2 + x3 + x4 + x5 = 1000

prob += lpSum(coef_al[i] * x[i] for i in range(5)) >= 300, "Aluminum content"
prob += lpSum(coef_graf[i] * x[i] for i in range(5)) >= 15, "Graphite content"
prob += lpSum(coef_sil[i] * x[i] for i in range(5)) >= 35, "Silicon content"

prob.writeLP("p1-MetalIngotProblem.lp")

prob.solve()

print("Status:", LpStatus[prob.status])

for v in prob.variables():
    print(v.name, "=", v.varValue)

