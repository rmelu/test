
# Dati
P_inf = 0.6
P_eco = 0.4
P_sup_given_inf = 0.7
P_sup_given_eco = 0.5

# 1. Probabilità totale di aver superato
P_sup = P_sup_given_inf * P_inf + P_sup_given_eco * P_eco

# 2. Probabilità condizionata inversa (Bayes)
P_inf_given_sup = (P_sup_given_inf * P_inf) / P_sup

print("P(superato) =", P_sup)
print("P(Informatica | superato) =", P_inf_given_sup)
