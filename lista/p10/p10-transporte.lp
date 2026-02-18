\* Transporte_Computadores *\
Minimize
Custo_Total: 170 Recife_Manaus + 140 Recife_PortoAlegre + 100 Recife_Salvador
 + 280 SP_Manaus + 220 SP_PortoAlegre + 80 SP_Salvador + 50 Salvador_Manaus
 + 40 Salvador_PortoAlegre + 900 prod_Recife + 800 prod_SP
Subject To
Demanda_Manaus: Recife_Manaus + SP_Manaus + Salvador_Manaus = 300
Demanda_PortoAlegre: Recife_PortoAlegre + SP_PortoAlegre
 + Salvador_PortoAlegre = 400
Fluxo_Recife: Recife_Manaus + Recife_PortoAlegre + Recife_Salvador
 - prod_Recife = 0
Fluxo_SP: SP_Manaus + SP_PortoAlegre + SP_Salvador - prod_SP = 0
Fluxo_Salvador: Recife_Salvador + SP_Salvador - Salvador_Manaus
 - Salvador_PortoAlegre = 0
Bounds
 prod_Recife <= 500
 prod_SP <= 500
End
