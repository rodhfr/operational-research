from pulp import LpProblem, LpMinimize, LpVariable, lpSum, value, LpStatus

cust = [0.5, 0.2, 0.3, 0.8]
cal = [400, 200, 150, 500]
choc = [3, 2, 0, 0]
sug = [2, 2, 4, 4]
gor = [2, 4, 1, 5]

custo: dict[str, float] = {
    "biscoito": cust[0],
    "sorvete": cust[1],
    "refri": cust[2],
    "torta": cust[3],
}

calorias: dict[str, int] = {
    "biscoito": cal[0],
    "sorvete": cal[1],
    "refri": cal[2],
    "torta": cal[3],
}

chocolate: dict[str, int] = {
    "biscoito": choc[0],
    "sorvete": choc[1],
    "refri": choc[2],
    "torta": choc[3],
}

sugar: dict[str, int] = {
    "biscoito": sug[0],
    "sorvete": sug[1],
    "refri": sug[2],
    "torta": sug[3],
}

gordura: dict[str, int] = {
    "biscoito": gor[0],
    "sorvete": gor[1],
    "refri": gor[2],
    "torta": gor[3],
}

x: dict[str, LpVariable] = {
    "biscoito": LpVariable("biscoito", lowBound=0),
    "sorvete": LpVariable("sorvete", lowBound=0),
    "refri": LpVariable("refri", lowBound=0),
    "torta": LpVariable("torta", lowBound=0),
}


model: LpProblem = LpProblem(name="merenda problem, LpMinimize")

model += lpSum(custo[material] * x[material] for material in x), "Total cost"
model += lpSum(calorias[material] * x[material] for material in x) >= 500, "min_calorias"
model += (
    lpSum(chocolate[material] * x[material] for material in x) >= 6, "min_chocolate"
)
model += lpSum(sugar[material] * x[material] for material in x) >= 10, "min_sugar"
model += lpSum(gordura[material] * x[material] for material in x) >= 8, "min_gordura"

model.solve()
model.writeLP("dieta-info.lp")

print("Status: ", LpStatus[model.status])
for material in x:
    print(f"{material}: {x[material].varValue}")
print(f"Custo total R$: {value(model.objective)}")
