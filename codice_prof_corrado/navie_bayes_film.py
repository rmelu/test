import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class SimpleNaiveBayes:
    def __init__(self) -> None:
        self.prior = {}             # Probabilità delle classi (P(classe))
        self.feature_probs = {}     # Probabilità delle feature (P(feature | classe))
    
    def fit(self, X, y):
        n = len(y)
        classi = set(y)

        for cls in classi:
            self.prior[cls] = y.count(cls) / n

        for cls in classi:
            X_cls = [x for x, label in zip(X, y) if label == cls]
            self.feature_probs[cls] = []
            for i in range(len(X[0])):  # per ogni feature
                valori = [x[i] for x in X_cls]
                totale = len(valori)
                probs = {}
                for v in set(valori):
                    probs[v] = valori.count(v) / totale
                self.feature_probs[cls].append(probs)

X = [
    ("fantascienza", "anni_80"),
    ("horror", "anni_80"),
    ("commedia", "anni_2000"),
    ("dramma", "anni_2000"),
    ("fantascienza", "anni_80"),
    ("commedia", "anni_90")
]

y = ["Stranger Things", "Stranger Things", "Friends", "Breaking Bad", "Stranger Things", "Friends"]

clf = SimpleNaiveBayes()    
clf.fit(X, y)

print("Prior:", clf.prior)
print("Feature probabilities:", clf.feature_probs)


# Dizionario di prior (esempio)
prior = {"Stranger Things": 0.5, "Friends": 0.33, "Breaking Bad": 0.17}

# Lista di colori (uno per ogni barra)
colors = ["purple", "blue", "green"]

plt.bar(prior.keys(), prior.values(), color=colors)
plt.title("Probabilità a priori delle serie TV")
plt.ylabel("Probabilità")
plt.show()










































































































































































































































































































"""

class SimpleNaiveBayes: Definisci una classe chiamata SimpleNaiveBayes. È come un “modello” che contiene sia dati che funzioni.

def __init__(self): È il costruttore della classe.

    Si esegue automaticamente quando crei un oggetto:

clf = SimpleNaiveBayes()
        Serve per inizializzare le variabili interne (self.prior, self.feature_probs).

    self.prior = {} Dizionario vuoto che conterrà le probabilità delle classi (P(classe)).

    self.feature_probs = {} Dizionario vuoto che conterrà le probabilità delle caratteristiche (P(feature | classe)).

👉 In pratica: quando crei l’oggetto, parte __init__ e prepara lo “scheletro” dove poi verranno salvati i dati durante l’addestramento.

"""