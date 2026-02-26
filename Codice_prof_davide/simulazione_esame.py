"""spiega in max 10 righe le carateristiche di una frazione distribuzione di probabilita?
    dice una mappa di possibilità, ovvero è l'identikit di un fenomeno statistico dice dove "cacono" più spesso i risultati.

è una funzione! che descrive la probabilita al variare di x 

2)  dopo aver spiegato cose è la verosimiglianza parla del metodo di massima verosimiglianza?

3) che cosa differenza il metodo di massima vorosimiglianza del metodo bayesiano

4)che cos differenza il metodo di massima verosimiglianza del metodo bayesiano 

5) che cosè la funzione di massa di probabilità?
6) che cosè la funzione cumulativa (o cmf)?


5.5) una funzione che associa ad ogni singolo evento del fenomeno discreto una probabilita

5.3) formula  ?

6.6) la funzione di ripetizione o funzione cumulativa, spesso indicata come cdf 

cosa significa rifiutare ipotesi nulla?

rifiutate l'ipotesi nulla significa concludere che le prove fornire dai dati sono sufficienti per affermare che il fenomeno osservato non è dovuto al (devi finire )

si calcolo tutto con p value, dobbiamo spiegare test di ipotesi, o ipotesi

devi completare con p valeola probabilita di un valore , se maggiore non rifiutiamo ma se un inore non rifiutiamo


parla dei test ad una coda e a due code spiegandone la differenza ?

scri il codice python che faccia il grafico di una gauziana com media mu = 100 e varianza = 10 


"""

import numpy as np
from scipy.stats import norm
mu = 100
varianza = 10
sigma = np.sqrt(varianza)

x = 105

altezza = norm.pdf(x, loc=mu, scale=sigma)
print(f"l'altezza della curva nel punto {x} è: {altezza}")

"""
cdf pdf ppf rvs 

genera un campio casuale che si distribuisce con una norma 
standard media zero e std = 1
"""
zz= sp.stats.norm.rvs(size = 10)

print(zz)


mu = 170
sigma = 10(std)
x_soglia = 150

probabilita_bassa = norm.cdf(x_soglia, loc = mu, scala = sigma)
print(f"probabilita (x < 150cm) {probabilita_bassa * 100:.2f}%")


"""
 sulla base dei seguenti valorri ottenuti su un campione casuale proveniente da una popolazione normale
1.1 3.1, 4.2, 4.6, 5.0, 5.2, 5.3 6.5, 8.4, 9.6
verificare l'ipotesi Ho: mu = 4 al llivello di significativa  alfa = 0.01
"""

su un campione di 200 elementi proveniente da una popolazione normale si è ottenuta una media pari a 24 è una varianza campionaria pari a 40.
verifica l'ipotesi  Ho : mu = 25 con significativa  alfa = 0.05



ia 1 
1. Carico il dataset (CSV).
2. Pulisco i dati se necessario.
3. Creo eventuali nuove colonne (es. Revenue = Quantity * Price).
4. Raggruppo i dati (groupby).
5. Applico un’aggregazione (sum, mean, count…).
6. Ordino i risultati se serve.
7. Produco i grafici richiesti (bar, line, pie).


import pandas as pd
import matplotlib.pyplot as plt

# 1. Carico il dataset
df = pd.read_csv("file.csv")

# 2. Pulisco i dati se necessario
df = df.dropna()   # oppure df.fillna(...)

# 3. Creo eventuali nuove colonne
df['Revenue'] = df['Quantity'] * df['Price']   # esempio

# 4. Raggruppo i dati
agg = df.groupby('Country')

# 5. Applico un’aggregazione
agg_sum = agg['Revenue'].sum()

# 6. Ordino i risultati se serve
agg_sum = agg_sum.sort_values(ascending=False)

# 7. Produco i grafici richiesti
agg_sum.plot(kind='bar')
plt.title("Revenue per Country")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.show()
