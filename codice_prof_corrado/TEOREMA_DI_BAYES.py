# Dati del problema
sensibilita = 0.99
specificita = 0.99
prevalenza = 0.005

# Probabilità complementari
p_malato = prevalenza
p_sano = 1 - prevalenza

p_pos_malato = sensibilita
p_pos_sano = 1 - specificita  # falso positivo

# Probabilità totale di test positivo
p_pos = p_pos_malato * p_malato + p_pos_sano * p_sano

# Teorema di Bayes
p_malato_given_pos = (p_pos_malato * p_malato) / p_pos

print(p_malato_given_pos)


malati = 50
sani = 9950

positivi_veri = 49
falsi_positivi = 100

totale_positivi = positivi_veri + falsi_positivi

prob = positivi_veri / totale_positivi
print(prob)
