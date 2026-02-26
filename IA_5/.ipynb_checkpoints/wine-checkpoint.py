from ucimlrepo import fetch_ucirepo
from sklearn.datasets import load_wine
import pandas as pd
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


wine = fetch_ucirepo(id=109)
wine = load_wine()
df = pd.DataFrame(wine.data, columns=wine.feature_names)
df['target'] = wine.target

# Visualizzare le prime righe del set di dati
print(df.head())

# Ottieni un riepilogo del set di dati (tipi di dati, conteggi non nulli, ecc.)
print(df.info())

# Statistiche di sintesi delle colonne numeriche
print(df.describe())

# Contare il numero di campioni per ogni classe
print(df['target'].value_counts())
print(df.shape)

# Controllare la presenza di valori mancanti
print(df.fillna(df.mean()).head())

#voglio cancellare le righe doppie e duplicati o valori mancanti
df = df.drop_duplicates()
df = df.dropna()


#analisi univariata
plt.figure(figsize=(10, 6))
df['alcohol'].hist(bins=20)
plt.title('Distribuzione dell\'alcol')
plt.xlabel('Alcol')
plt.ylabel('Frequenza')
plt.show()

#facciamo analisi bivariata
plt.figure(figsize=(10, 6))
plt.scatter(df['alcohol'], df['malic_acid'], c=df['target'], cmap='viridis')
plt.title('Alcol vs Acido Malico')
plt.xlabel('Alcol')
plt.ylabel('Acido Malico')
plt.colorbar(label='Classe Target')
plt.show()

#analisi multivariata
plt.figure(figsize=(10, 6))
pd.plotting.scatter_matrix(df.drop('target', axis=1), c=df['target'], cmap='viridis', diagonal='hist')
plt.suptitle('Matrice di dispersione multivariata')
plt.show()  

#indentifichiamo modelli e tendenze nei dati, ad esempio, possiamo osservare che le classi target sono ben separate in alcune coppie di caratteristiche, 
# come 'alcohol' e 'malic_acid'. Questo suggerisce che queste caratteristiche potrebbero essere utili per la classificazione.
df['alcohol'].hist(bins=20)
plt.title('Distribuzione dell\'alcol')
plt.xlabel('Alcol')
plt.ylabel('Frequenza')
plt.show()

df['malic_acid'].hist(bins=20)
plt.title('Distribuzione dell\'acido malico')
plt.xlabel('Acido Malico')
plt.ylabel('Frequenza')
plt.show()  

df['color_intensity'].hist(bins=20)
plt.title('Distribuzione dell\'intensità del colore')
plt.xlabel('Intensità del colore')
plt.ylabel('Frequenza')
plt.show()  

#riduzione della dimensionalità con PCA ovvero analisi delle componenti principali
from sklearn.decomposition import PCA   
pca = PCA(n_components=2)
X_pca = pca.fit_transform(df.drop('target', axis=1))    
plt.figure(figsize=(10, 6))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=df['target'], cmap='viridis')
plt.title('PCA - Analisi delle Componenti Principali')
plt.xlabel('Componente Principale 1')
plt.ylabel('Componente Principale 2')
plt.colorbar(label='Classe Target')
plt.show()

#conclusione e prossimi passi ovvero abbiamo identificato modelli e tendenze nei dati, ad esempio, 
# possiamo osservare che le classi target sono ben separate in alcune coppie di caratteristiche, 
# come 'alcohol' e 'malic_acid'. Questo suggerisce che queste caratteristiche potrebbero essere utili per la classificazione. 
# Inoltre, l'analisi delle componenti principali (PCA) ha mostrato una buona separazione tra le classi target, indicando che 
# la riduzione della dimensionalità potrebbe essere efficace per migliorare le prestazioni del modello. I prossimi passi potrebbero 
# includere la costruzione di modelli di classificazione utilizzando queste caratteristiche e la valutazione delle loro prestazioni.
print("\n")
print("Conclusioni e prossimi passi:")
print("Abbiamo identificato modelli e tendenze nei dati, " \
"ad esempio, possiamo osservare che le classi target sono ben " \
"separate in alcune coppie di caratteristiche, come 'alcohol' e 'malic_acid'. " \
"Questo suggerisce che queste caratteristiche potrebbero essere utili per la classificazione. " \
"Inoltre, l'analisi delle componenti principali (PCA) ha mostrato una buona separazione tra le classi target, " \
"indicando che la riduzione della dimensionalità potrebbe essere efficace per migliorare le prestazioni del modello. " \
"I prossimi passi potrebbero includere la costruzione di modelli di classificazione utilizzando queste caratteristiche e la valutazione delle loro prestazioni.")



"""


# Dividi il dataset in training e test set
X = df.drop('target', axis=1)
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

"""