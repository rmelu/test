

"""Calcolo di P(Malato | Positivo) con il teorema di Bayes

Vuoi stimare la probabilità di essere malato dato un test positivo. Con Bayes:
P(Malato∣Positivo)=P(Positivo∣Malato)⋅P(Malato)P(Positivo∣Malato)⋅P(Malato)+P(Positivo∣Sano)⋅P(Sano)P(\text{Mala
  
  P(Malato∣Positivo)=0.99⋅0.010.99⋅0.01+0.05⋅0.99=0.00990.0099+0.0495=0.00990.0594≈0.1667P(\text{Malato}\mid \text{Positivo})=\frac{0.99\cdot 0.01}{0.99\cdot 0.01+0.05\cdot 0.99}=\frac{0.0099}{0.0099+0.0495}=\frac{0.0099}{0.0594}\approx 0.1667

Quindi circa 16.67%16.67\%.


Come usare “teorema_bayes_completo” con i tuoi parametri

Se la funzione accetta i parametri come li hai indicati:

    p_a_dato_b: 0.990.99 (sensibilità)

    p_b: 0.010.01 (prevalenza)

    p_a_dato_non_b: 0.050.05 (falsi positivi)

Allora deve calcolare:
P(B∣A)=p_a_dato_b⋅p_bp_a_dato_b⋅p_b+p_a_dato_non_b⋅(1−p_b)P(B\mid A)=\frac{p\_a\_dato\_b\cdot p\_b}{p\_a\_dato\_b\cdot p\_b+p\_a\_dato\_non\_b\cdot (1-p\_b)}"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def teorema_bayes_completo(p_a_dato_b, p_b, p_a_dato_non_b):
    return (p_a_dato_b * p_b) / (p_a_dato_b * p_b + p_a_dato_non_b * (1 - p_b))

# Prevalenza (prior): P(Malattia)
p_malattia = 0.02   # 2%

# Test diagnostico
sensibilita = 0.92               # P(Test+ | Malato)
specificita = 0.95               # P(Test- | Sano)
falso_positivo = 1 - specificita # P(Test+ | Sano)
falso_negativo = 1 - sensibilita # P(Test- | Malato)

# Sequenza reale dei test effettuati
test_seq = ['+', '-', '+', '+', '-']

# Storia della probabilità
storia_probabilita = [p_malattia]

for risultato in test_seq:
    if risultato == '+':
        p_a_dato_b = sensibilita       # P(Test+ | Malato)
        p_a_dato_non_b = falso_positivo # P(Test+ | Sano)
    else:  # risultato == '-'
        p_a_dato_b = falso_negativo    # P(Test- | Malato)
        p_a_dato_non_b = specificita   # P(Test- | Sano)

    p_malattia = teorema_bayes_completo(p_a_dato_b, p_malattia, p_a_dato_non_b)
    storia_probabilita.append(p_malattia)
    print(f"Dopo '{risultato}': P(Malattia) = {p_malattia:.4f}")

# Decisione finale
soglia = 0.7
if p_malattia > soglia:
    print("⚠️ Il paziente è probabilmente MALATO")
else:
    print("✅ Il paziente è probabilmente SANO")

# Plot dell'evoluzione
plt.plot(storia_probabilita, marker='o')
plt.xlabel("Numero test osservati")
plt.ylabel("Probabilità di malattia")
plt.title("Aggiornamento Bayesiano sequenziale")
plt.grid(True)
plt.show()
