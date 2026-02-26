import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# Esercizio 1
# Scrivi il codice di Aggiornamento Bayesiano sequenziale
# Stima della probabilità di una email di Spam e se supera la soglia predefenita (ad es 0.7)
# scrivi se è o non è una mail di Spam
# Prior: P(spam)= 0.4
# Osserviamo una delle parole in una email ed aggiorniamo la probabilità

# Likelihood P(parola | Spam) e P(parola | Non-Spam)

def teorema_bayes_completo(p_a_dato_b, p_b, p_a_dato_non_b):
    """Calcola P(Spam | parola)"""
    return (p_a_dato_b * p_b) / (p_a_dato_b * p_b + p_a_dato_non_b * (1 - p_b))

lik_spam = {
    "win":   0.7,
    "meeting":0.05,
    "offer": 0.6,
    "hello": 0.02,
    "prize": 0.8,
    "project":0.04,
    "update": 0.10,
    "invoice":0.01
}

lik_nonspam = {
    "win":   0.1,
    "meeting":0.2,
    "offer": 0.05,
    "hello": 0.3,
    "prize": 0.08,
    "project":0.25,
    "update": 0.15,
    "invoice":0.4
}

# sequenza parole osservate
#parole = ["win", "meeting", "project", "offer", "prize", "win"]
#secondo esercizio cambia le parole per testare
parole = ["win", "hello", "offer", "update", "project", "invoice", "prize", "hello", "prize", "win", "meeting", "offer", "update", "project", "invoice", "prize", "win", "meeting"]

# Prior iniziale
p_spam = 0.4
soglia = 0.7

for parola in parole:
    p_a_dato_b = lik_spam[parola]
    p_a_dato_non_b = lik_nonspam[parola]
    
    # Aggiornamento Bayesiano
    p_spam = teorema_bayes_completo(p_a_dato_b, p_spam, p_a_dato_non_b)
    print(f"Dopo '{parola}': P(Spam) = {p_spam:.4f}")

# Decisione finale
if p_spam > soglia:
    print("📧 La mail è classificata come SPAM")
else:
    print("📧 La mail NON è SPAM")

# Creiamo il grafico a barre
plt.bar(lik_spam.keys(), lik_spam.values(), color='green', alpha=0.6, label='P(parola | Spam)')
plt.bar(lik_nonspam.keys(), lik_nonspam.values(), color='blue', alpha=0.6, label='P(parola | Non-Spam)')
plt.xlabel('Parole')
plt.ylabel('Probabilità')
plt.title('Likelihood delle parole in Spam e Non-Spam')
plt.legend()
plt.grid(True)
plt.show()  