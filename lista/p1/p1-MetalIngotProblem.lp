\* Minimize_costs_of_metal_ingots *\
Minimize
OBJ: 1.2 aco + 1.8 aluminio + 10 briquete_aluminio + 3.8 briquete_silicio
 + 0.5 ferro
Subject To
1000: aco + aluminio + briquete_aluminio + briquete_silicio + ferro = 1000
_C1: 0.1 aco + 0.35 aluminio + briquete_aluminio >= 300
_C2: 0.05 aco + 0.01 aluminio + 0.005 ferro >= 15
_C3: 0.04 aco + 0.01 aluminio + briquete_silicio + 0.08 ferro >= 35
End
