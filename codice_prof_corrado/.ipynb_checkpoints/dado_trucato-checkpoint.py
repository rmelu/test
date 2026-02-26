import matplotlib.pyplot as plt

def teorema_bayes(p_a_dato_b, p_b, p_a):
    """
    Calcola P(B|A)=P(A|B)*P(B) / P(A)
    
    Arg
    p_a_dato_b : P(A|B) - verosimiglianza
    p_b : P(B) - probabilità a priori
    p_a : P(A) - evidenza

    Returns
    P(B|A) - probabilità a posteriori
    """
    return(p_a_dato_b*p_b) / p_a

def teorema_bayes_completo(p_a_dato_b, p_b, p_a_dato_non_b):
    p_non_b = 1 - p_b
    p_a = p_a_dato_b * p_b + p_a_dato_non_b * p_non_b
    return teorema_bayes(p_a_dato_b, p_b, p_a)
# Aggiornamento Bayesiano sequenziale

p_6_dadotuccato = 0.30 # P(6 | dado truccato)
p_6_dadoequo = 1/6  # P(6 | dado equo)

lanci = [6, 4, 2, 1, 1, 6, 6, 3, 6, 5, 6]

p_dadotuccato = 0.50
storia_probabilita = [p_dadotuccato]

for i, lancio in enumerate(lanci, 1):
    if lancio == 6:
        p_evidenza_dadotuccato = p_6_dadotuccato
        p_evidenza_dadoequo = p_6_dadoequo
    else:
        p_evidenza_dadotuccato = 1 - p_6_dadotuccato
        p_evidenza_dadoequo = 1 - p_6_dadoequo

    p_dadotuccato = teorema_bayes_completo(p_evidenza_dadotuccato, p_dadotuccato, p_evidenza_dadoequo)
    storia_probabilita.append(p_dadotuccato)

    print(f"Lancio{i}: {lancio} -> P(Dado Truccato) = {p_dadotuccato:.4f}")     
print(f"\nProbabilità finale: {p_dadotuccato:.4f}= {p_dadotuccato:.2%}")

plt.plot(storia_probabilita, marker='o')
plt.title("Aggiornamento Bayesiano - Dado Truccato")
plt.xlabel("Numero di lanci")
plt.ylabel("P(Dado Truccato)")
plt.ylim(0, 1)
plt.grid()
plt.show()      
