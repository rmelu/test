"""import numpy as np #importa la libreria numpy per la manipolazione degli array
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression #importa il modello di regressione lineare
from sklearn.preprocessing import PolynomialFeatures #importa la funzione per creare caratteristiche polinomiali
from sklearn.neural_network import MLPRegressor #importa il modello di rete neurale
from dati import X, y

# ---------------------------
# 1) MODELLO LINEARE
# ---------------------------
model_linear = LinearRegression()
model_linear.fit(X, y)
y_pred_linear = model_linear.predict(X)

print("LINEARE")
print("Coefficiente:", model_linear.coef_)
print("Intercetta:", model_linear.intercept_)
print("Predizione per x=6:", model_linear.predict([[6]]))
print()


# ---------------------------
# 2) MODELLO POLINOMIALE (grado 3)
# ---------------------------
poly = PolynomialFeatures(degree=3) #funzione matemetica che può piegarsi fino a tre volte la sua forma generale
X_poly = poly.fit_transform(X) # prende X originale e la trasforma in una matrice con più colonne per ogni potenza di x tipo 1	x	x²	x³

model_poly = LinearRegression() #cosa succede se usiamo la regressione lineare su questi nuovi dati
model_poly.fit(X_poly, y) # addestra il modello lineare su questi nuovi dati
y_pred_poly = model_poly.predict(X_poly) #predice y usando i nuovi dati trasformati

print("POLINOMIALE (grado 3)")
print("Coefficiente:", model_poly.coef_)
print("Intercetta:", model_poly.intercept_)
print("Predizione per x=6:", model_poly.predict(poly.transform([[6]])))
print()


# ---------------------------
# 3) RETE NEURALE (MLP)
# ---------------------------
model_mlp = MLPRegressor(hidden_layer_sizes=(10,10), max_iter=2000)
model_mlp.fit(X, y)
y_pred_mlp = model_mlp.predict(X)

print("RETE NEURALE (MLP)")
print("Predizione per x=6:", model_mlp.predict([[6]]))
print()


# ---------------------------
# 4) GRAFICO
# ---------------------------
plt.scatter(X, y, color='black', label='Dati reali')

# Ordiniamo X per un grafico più pulito
X_sorted = np.sort(X, axis=0)

# Predizioni ordinate
y_linear_sorted = model_linear.predict(X_sorted)
y_poly_sorted = model_poly.predict(poly.transform(X_sorted))
y_mlp_sorted = model_mlp.predict(X_sorted)

plt.plot(X_sorted, y_linear_sorted, color='red', label='Lineare')
plt.plot(X_sorted, y_poly_sorted, color='green', label='Polinomiale (grado 3)')
plt.plot(X_sorted, y_mlp_sorted, color='blue', label='Rete neurale')

plt.xlabel("X")
plt.ylabel("y")
plt.title("Confronto modelli: Lineare, Polinomiale, Rete Neurale")
plt.legend()
plt.show()
"""

"""
Una rete neurale nel tuo esempio rappresenta un modello di machine learning più flessibile, capace di imparare relazioni anche molto complesse tra X e y.
È come se, invece di usare una retta o un polinomio, tu dessi alla macchina un “mini cervello” fatto di nodi collegati tra loro.

Ti spiego esattamente cosa significa, senza misteri.
🧠 Che cos’è una rete neurale (nel tuo codice)?

Quando scriviamo:

model_mlp = MLPRegressor(hidden_layer_sizes=(10,10), max_iter=2000)
model_mlp.fit(X, y)

stai creando una rete
stai creando una rete neurale multilayer perceptron (MLP), cioè:

    1 livello di input (la tua X)

    2 livelli nascosti (hidden layers)

    1 livello di output (la predizione)

La configurazione (10,10) significa:

    primo livello nascosto: 10 neuroni

    secondo livello nascosto: 10 neuroni

È una piccola rete, ma già molto più potente di una retta o di un polinomio.
🎯 Cosa rappresenta la rete neurale?

Rappresenta un modello non lineare, cioè una funzione molto flessibile che può assumere forme complesse.

In pratica:

    la retta può piegarsi 0 volte

    il polinomio di grado 3 può piegarsi 2 volte

    la rete neurale può piegarsi quante volte vuole, in base ai neuroni

È come avere una curva che si adatta ai dati in modo intelligente.
🔍 Come funziona dentro?

Ogni neurone fa una cosa semplicissima:

    prende un valore in input

    lo moltiplica per un peso

    aggiunge un bias

    applica una funzione (ReLU, tanh, ecc.)

    manda il risultato al neurone successivo

La rete intera è solo un’enorme combinazione di queste operazioni.

Durante il training:

    la rete fa una predizione

    calcola l’errore (MSE)

    aggiusta i pesi per ridurre l’errore

    ripete migliaia di volte

Alla fine “impara” la forma dei tuoi dati.
🎨 Visivamente: cosa rappresenta rispetto agli altri modelli

Modello lineare (semplice)
Codice

 /
/

Polinomiale grado 3 (curva a S)

   \
    \__
        \

        Rete neurale (molto flessibile)
           \      __
    \    /
     \__/  \__
            /

            La rete neurale può creare curve molto più complesse.

            🧩 Quando è utile la rete neurale?

    quando i dati non seguono una forma semplice

    quando un polinomio non basta

    quando vuoi un modello che “capisca” relazioni non lineari

    quando vuoi sperimentare con un modello più moderno

Nel tuo caso, con pochi dati, la rete neurale farà una curva simile al polinomio, ma più morbida.
🎓 In sintesi

La rete neurale rappresenta:

    un modello molto flessibile

    capace di imparare relazioni complesse

    costruito con neuroni e pesi

    addestrato per ridurre l’errore

    più potente di una retta o un polinomio

È il passo successivo naturale nel machine learning.


"""














import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.neural_network import MLPRegressor
from dati import X, y

# ---------------------------
# 1) MODELLO LINEARE
# ---------------------------
model_linear = LinearRegression()
model_linear.fit(X, y)
y_pred_linear = model_linear.predict(X)

print("LINEARE")
print("Coefficiente:", model_linear.coef_)
print("Intercetta:", model_linear.intercept_)
print("Prezzo previsto per 150 mq:", model_linear.predict([[150]]))
print()

# ---------------------------
# 2) MODELLO POLINOMIALE (grado 3)
# ---------------------------
poly = PolynomialFeatures(degree=3) #funzione matemetica che può piegarsi fino a tre volte la sua forma generale
X_poly = poly.fit_transform(X)

model_poly = LinearRegression()
model_poly.fit(X_poly, y)
y_pred_poly = model_poly.predict(X_poly)

print("POLINOMIALE (grado 3)")
print("Coefficiente:", model_poly.coef_)
print("Intercetta:", model_poly.intercept_)
print("Prezzo previsto per 150 mq:", model_poly.predict(poly.transform([[150]])))
print()

# ---------------------------
# 3) RETE NEURALE (MLP)
# ---------------------------
model_mlp = MLPRegressor(hidden_layer_sizes=(10,10), max_iter=2000)
model_mlp.fit(X, y)
y_pred_mlp = model_mlp.predict(X)

print("RETE NEURALE (MLP)")
print("Prezzo previsto per 150 mq:", model_mlp.predict([[150]]))
print()

# ---------------------------
# 4) GRAFICO
# ---------------------------
plt.scatter(X, y, color='black', label='Dati reali')

X_sorted = np.sort(X, axis=0)

y_linear_sorted = model_linear.predict(X_sorted)
y_poly_sorted = model_poly.predict(poly.transform(X_sorted))
y_mlp_sorted = model_mlp.predict(X_sorted)

plt.plot(X_sorted, y_linear_sorted, color='red', label='Lineare')
plt.plot(X_sorted, y_poly_sorted, color='green', label='Polinomiale (grado 3)')
plt.plot(X_sorted, y_mlp_sorted, color='blue', label='Rete neurale')

plt.xlabel("Metri quadri")
plt.ylabel("Prezzo (migliaia €)")
plt.title("Prezzi case ALBANANO LAZIALE: confronto modelli")
plt.legend()
plt.show()
