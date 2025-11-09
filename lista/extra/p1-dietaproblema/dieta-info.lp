\* merenda_problem,_LpMinimize *\
Minimize
OBJ: 0.5 biscoito + 0.3 refri + 0.2 sorvete + 0.8 torta
Subject To
min_calorias: 400 biscoito + 150 refri + 200 sorvete + 500 torta >= 500
min_chocolate: 3 biscoito + 2 sorvete >= 6
min_gordura: 2 biscoito + refri + 4 sorvete + 5 torta >= 8
min_sugar: 2 biscoito + 4 refri + 2 sorvete + 4 torta >= 10
End
