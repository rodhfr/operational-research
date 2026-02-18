"""
Exercício 10 - Problema de Fluxo de Custo Mínimo (Transporte)

Uma empresa produz computadores em São Paulo (até 500) e Recife (até 500).
Clientes: Porto Alegre (400 un) e Manaus (300 un).
Produção: SP R$800/un, Recife R$900/un.
Salvador pode ser usado como ponto intermediário.

Custos de transporte (R$/unidade):
            Salvador    Porto Alegre    Manaus
São Paulo      80          220           280
Recife        100          140           170
Salvador       -            40            50

Minimizar custo total (produção + transporte).
"""

from pulp import (
    LpProblem, LpMinimize, LpVariable, LpStatus, value, lpSum
)

print("=" * 65)
print("EXERCÍCIO 10 - Fluxo de Custo Mínimo")
print("Produção e Transporte de Computadores")
print("=" * 65)

prob = LpProblem("Transporte_Computadores", LpMinimize)

# ── Variáveis de decisão ─────────────────────────────────────────────────
# Produção
p_sp = LpVariable("prod_SP", lowBound=0, upBound=500)
p_re = LpVariable("prod_Recife", lowBound=0, upBound=500)

# Transporte: x_origem_destino
# De São Paulo
x_sp_sal = LpVariable("SP_Salvador", lowBound=0)
x_sp_poa = LpVariable("SP_PortoAlegre", lowBound=0)
x_sp_man = LpVariable("SP_Manaus", lowBound=0)

# De Recife
x_re_sal = LpVariable("Recife_Salvador", lowBound=0)
x_re_poa = LpVariable("Recife_PortoAlegre", lowBound=0)
x_re_man = LpVariable("Recife_Manaus", lowBound=0)

# De Salvador (intermediário)
x_sal_poa = LpVariable("Salvador_PortoAlegre", lowBound=0)
x_sal_man = LpVariable("Salvador_Manaus", lowBound=0)

# ── Função Objetivo ──────────────────────────────────────────────────────
# Custo de produção + custo de transporte
custo_producao = 800 * p_sp + 900 * p_re

custo_transporte = (
    80 * x_sp_sal + 220 * x_sp_poa + 280 * x_sp_man
    + 100 * x_re_sal + 140 * x_re_poa + 170 * x_re_man
    + 40 * x_sal_poa + 50 * x_sal_man
)

prob += custo_producao + custo_transporte, "Custo_Total"

# ── Restrições ───────────────────────────────────────────────────────────
# Conservação de fluxo em SP: produção = saída
prob += x_sp_sal + x_sp_poa + x_sp_man == p_sp, "Fluxo_SP"

# Conservação de fluxo em Recife: produção = saída
prob += x_re_sal + x_re_poa + x_re_man == p_re, "Fluxo_Recife"

# Conservação de fluxo em Salvador: entrada = saída (transbordo)
prob += x_sp_sal + x_re_sal == x_sal_poa + x_sal_man, "Fluxo_Salvador"

# Demanda em Porto Alegre
prob += x_sp_poa + x_re_poa + x_sal_poa == 400, "Demanda_PortoAlegre"

# Demanda em Manaus
prob += x_sp_man + x_re_man + x_sal_man == 300, "Demanda_Manaus"

# ── Resolver ─────────────────────────────────────────────────────────────
prob.writeLP("lista/p10/p10-transporte.lp")
prob.solve()

print(f"\nStatus: {LpStatus[prob.status]}")

print(f"\n--- Produção ---")
print(f"  São Paulo: {value(p_sp):.0f} unidades")
print(f"  Recife:    {value(p_re):.0f} unidades")

print(f"\n--- Transporte ---")
routes = [
    ("SP → Salvador", x_sp_sal, 80),
    ("SP → Porto Alegre", x_sp_poa, 220),
    ("SP → Manaus", x_sp_man, 280),
    ("Recife → Salvador", x_re_sal, 100),
    ("Recife → Porto Alegre", x_re_poa, 140),
    ("Recife → Manaus", x_re_man, 170),
    ("Salvador → Porto Alegre", x_sal_poa, 40),
    ("Salvador → Manaus", x_sal_man, 50),
]

for name, var, custo_unit in routes:
    v = value(var)
    if v > 0.01:
        print(f"  {name}: {v:.0f} un (custo transporte: R${v * custo_unit:.0f})")

print(f"\n--- Custos ---")
print(f"  Produção:  R$ {value(custo_producao):.2f}")
print(f"  Transporte: R$ {value(custo_transporte):.2f}")
print(f"  TOTAL:     R$ {value(prob.objective):.2f}")

# Verificação
print(f"\n--- Verificação ---")
print(f"  Total produzido: {value(p_sp) + value(p_re):.0f}")
print(f"  Demanda total: {400 + 300} (Porto Alegre: 400, Manaus: 300)")
