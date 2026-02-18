\* Fabricas_de_Papel *\
Minimize
Custo_Total: 5000 dias_fabrica1 + 10000 dias_fabrica2
Subject To
Papel_fino: 8 dias_fabrica1 + 2 dias_fabrica2 >= 16
Papel_grosso: 2 dias_fabrica1 + 7 dias_fabrica2 >= 28
Papel_medio: dias_fabrica1 + dias_fabrica2 >= 6
End
