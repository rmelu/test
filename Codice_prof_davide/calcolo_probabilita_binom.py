"""import math

def binom_pmf(n, k, p):
    coeff = math.comb(n, k)              # coefficiente binomiale
    return coeff * (p**k) * ((1-p)**(n-k))

# esempio: n=5 prove, k=2 successi, p=0.5
print(binom_pmf(5, 2, 0.5))  # risultato: 0.3125


import math

# parametri del problema
n = 7          # numero di lanci
k = 3          # successi desiderati
p = 1/6        # probabilità di successo (es. fare 6 con un dado)

# formula binomiale
coeff = math.comb(n, k)
prob = coeff * (p**k) * ((1-p)**(n-k))

print("Probabilità:", prob)

#quale la probabilita di avere zero successi?
n = 7
k = 0
p = 1/6 
coeff = math.comb(n, k)
prob = coeff * (p**k) * ((1-p)**(n-k))  
print("Probabilità di zero successi:", prob)
"""

import math
#tre persone si danno appuntamento in un bar nella piazza della citta? poco pratici della citta non sanno che in quella piazza ci sono quatro bar?quale è la probabilita che tutte e tre scelgano lo stesso bar?


scelte = 4
persone = 3

prob = scelte * (1/scelte)**persone
print(prob)

#e indipendente 

# calcolare la probabilita che due persone vissute in luoghi ed epoche differenti uno siano nate lo stesso giorno del mese 

persone = 2

scelta = 1

prob = 365

#siano nati in entrabbi di mercoledi 

#in quanti modi 8 persono sedersi in 5 posti 
import math

n = 8
k = 5

modi = math.perm(n, k)   # disponibile da Python 3.8+
print(modi)


import math

modi = math.factorial(8) // math.factorial(8-5)
print(modi)
"""
a formula è:
P(n,k)=n!(n−k)!P(n,k) = \frac{n!}{(n-k)!}
"""
#un processo produttivo produce pezzi difettosi con probabilita p = 0,1
# si determini la probabilita che su 4 pezzi prodotti  siano difettosi : 0,1,2,3,4

import math

p = 0.1      # probabilità di difetto
n = 4        # numero di pezzi

for k in range(5):  # da 0 a 4 difettosi
    prob = math.comb(n, k) * (p**k) * ((1-p)**(n-k))
    print(f"P({k} difettosi) = {prob}")

# in una coza di 8 cavalli quante sono le possibili triple vincenti

# quando non conta l'ordine calcolo combinazione 


#domanda ? 
# m = 
# stimare la probabilita di compresse con quantita inferiore a 8,04ml

# stimare la probabilita di compresse con quantita superiore a 8,03 ml

