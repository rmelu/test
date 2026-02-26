# Valori delle vincite
vincita_6 = 10
vincita_45 = 1
perdita_123 = -4

# Probabilità
p_6 = 1/6
p_45 = 2/6
p_123 = 3/6

# Valore atteso
E = vincita_6 * p_6 + vincita_45 * p_45 + perdita_123 * p_123

print("Valore atteso del gioco:", E)
