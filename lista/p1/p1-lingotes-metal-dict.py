from pulp import *

prob = LpProblem("Minimize costs of metal ingots", LpMinimize)

total_max_weight = 1000

custos = {
    "aco": 1200/total_max_weight,
    "aluminio": 1800/total_max_weight,
    "ferro": 500/total_max_weight,
    "briquete_aluminio": 10000/total_max_weight,
    "briquete_silicio": 3800/total_max_weight
}

how_much_from_total = 100
alum = [10, 35, 0, 100, 0]
aluminio = {
    "aco": alum[0]/how_much_from_total,
    "aluminio":alum[1]/how_much_from_total,
    "ferro": alum[2]/how_much_from_total,
    "briquete_aluminio": alum[3]/how_much_from_total,
    "briquete_silicio": alum[4]/how_much_from_total
}

graf = [5,1,0.5,0,0]
grafite = {
    "aco": graf[0]/how_much_from_total,
    "aluminio":graf[1]/how_much_from_total,
    "ferro": graf[2]/how_much_from_total,
    "briquete_aluminio": graf[3]/how_much_from_total,
    "briquete_silicio": graf[4]/how_much_from_total
}

sil = [4,1,8,0,100]
silicio = {
    "aco": sil[0]/how_much_from_total,
    "aluminio":sil[1]/how_much_from_total,
    "ferro": sil[2]/how_much_from_total,
    "briquete_aluminio": sil[3]/how_much_from_total,
    "briquete_silicio": sil[4]/how_much_from_total
}

x = {
    "aco": LpVariable("aco", lowBound=0),
    "aluminio": LpVariable("aluminio", lowBound=0),
    "ferro": LpVariable("ferro", lowBound=0),
    "briquete_aluminio": LpVariable("briquete_aluminio", lowBound=0),
    "briquete_silicio": LpVariable("briquete_silicio", lowBound=0),
}


minimum_aluminum = 30/100
minimum_grafite = 1.5/100
minimum_silicio = 3.5/100

prob += lpSum(custos[material] * x[material] for material in x)

prob += lpSum(x[material] for material in x) == total_max_weight, f"{total_max_weight}"
prob
prob += lpSum(aluminio[material] * x[material] for material in x) >= minimum_aluminum*total_max_weight
prob += lpSum(grafite[material] * x[material] for material in x) >= minimum_grafite*total_max_weight
prob += lpSum(silicio[material] * x[material] for material in x) >= minimum_silicio*total_max_weight


prob.solve()

prob.writeLP("p1-MetalIngotProblem.lp")

print("Status: ", LpStatus[prob.status])
for material in x:
    print(f"{material}: {x[material].varValue} kg")
print(f"Custo total R$: {value(prob.objective)}")


