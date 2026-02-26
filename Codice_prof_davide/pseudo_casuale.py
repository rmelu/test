
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import bernoulli, binom

"""import random 
n_lancia= 100
risultati = []

for i in range(n_lancia):
    dado_1 = random.randint(1, 6)
    dado_2 = random.randint(1, 6)
    risultato = dado_1 + dado_2
    risultati.append(risultato)
print("Risultati dei lanci dei dadi:", risultati)
# Calcolo della frequenza di ciascun risultato
frequenza_7 = risultati.count(7)
print("simulazione di lanci di due dadi:")
print("Frequenza :", frequenza_7)

"""

# variabili casuale cos'è?
# ci sono due tipi di variabili casuali: discrete e continue
# variabili casuali discrete: assumono un numero finito o numerabile di valori
# variabili casuali continue: assumono un numero infinito di valori in un intervallo    

"""
#lanciare il dado 
def lancia_dado():
    return random.randint(1, 6) 
# simulare il lancio di due dadi
def lancia_due_dadi():
    dado_1 = lancia_dado()
    dado_2 = lancia_dado()
    return dado_1 + dado_2
# simulare n lanci di due dadi
def simula_lanci_due_dadi(n):
    risultati = []
    for _ in range(n):
        risultato = lancia_due_dadi()
        risultati.append(risultato)
    return risultati"""
# calcolare la frequenza di un risultato specifico
#scentific python 
#

"""
p = 0.3
x_bern = [1, 2]
y_bern = bernoulli.pmf(x_bern, p)


plt.stem(x_bern, y_bern)
plt.xticks([0,1])
plt.xlabel('x')
plt.ylabel('P(X=x)')
plt.title('Distribuzione di Bernoulli (p=0.3)')
plt.ylim(0, 1)
plt.show()"""



import math

def combinazione(n: int, k: int) -> int:
    if k < 0 or k > n:
        raise ValueError("k deve essere compreso tra 0 e n")
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

# Esempio
print(combinazione(3, 2))  # Output: 3
print(combinazione(5, 2))  # Output: 10


# ✅ Versione con scipy.special
from scipy.special import comb

def combinazione(n: int, k: int) -> int:
    return int(comb(n, k))

# Esempio
print(combinazione(3, 2))  # Output: 3
print(combinazione(5, 2))  # Output: 10
