from turtle import color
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
"""
    fetch_ucirepo: per scaricare dataset da UCI (anche se poi non lo usi davvero).

    load_wine: dataset vino già pronto da sklearn.

    pandas: per gestire tabelle (DataFrame).

    matplotlib.pyplot: per grafici.

    numpy: per operazioni numeriche.

    train_test_split: per dividere dati in train/test.

    StandardScaler: per standardizzare le feature numeriche.

    ColumnTransformer: per applicare trasformazioni a colonne specifiche.

    Pipeline: per concatenare preprocessing + modello.

    DecisionTreeClassifier: modello di classificazione ad albero.

    Metriche: accuracy_score, confusion_matrix, classification_report.

    Nota: from turtle import color qui è inutile.
"""
wine = fetch_ucirepo(id=109)
wine = load_wine()
df = pd.DataFrame(wine.data, columns=wine.feature_names)
df['target'] = wine.target

"""
Prima riga: scaricherebbe il dataset da UCI, ma subito dopo lo sovrascrivi.

wine = load_wine(): carica il dataset vino da sklearn.

wine.data: matrice delle feature.

wine.feature_names: nomi delle colonne.

wine.target: etichette di classe (tipo di vino).

df: DataFrame con tutte le feature + colonna target.
"""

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

"""
df.head(): prime 5 righe → per vedere com’è fatto il dataset.

df.info(): tipi di dati, numero di valori non nulli.

df.describe(): statistiche (media, std, min, max, quartili).

value_counts() su target: quanti esempi per ogni classe.

df.shape: numero di righe e colonne.

df.fillna(df.mean()).head(): mostra come sarebbe il df se riempissi i NaN con la media (ma non lo assegni, quindi non cambia il df).

drop_duplicates(): elimina righe duplicate.

dropna(): elimina righe con valori mancanti.

Risultato: dataset pulito, senza duplicati né NaN.
"""

#analisi univariata
plt.figure(figsize=(10, 6))
df['alcohol'].hist(bins=20)
plt.title('Distribuzione dell\'alcol')
plt.xlabel('Alcol')
plt.ylabel('Frequenza')
plt.show()

"""
Crea un istogramma della colonna alcohol.

Serve per vedere la distribuzione dei valori di alcol (simmetrica? skewed?).
"""

#facciamo analisi bivariata cambiamo anche colore del grafico.
plt.figure(figsize=(10, 6))
plt.scatter(df['alcohol'], df['malic_acid'], c=df['target'], cmap='viridis', edgecolor='k', alpha=0.7, s=100)
plt.title('Alcol vs Acido Malico')
plt.xlabel('Alcol')
plt.ylabel('Acido Malico')
plt.colorbar(label='Classe Target')
plt.show()

"""
    plt.scatter: grafico a dispersione.

    Asse x: alcohol, asse y: malic_acid.

    c=df['target']: colore dei punti in base alla classe.

    cmap='viridis': mappa di colori.

    Serve per vedere se le classi sono separabili usando queste due feature.
"""

#analisi multivariata (scatter matrix leggibile)lo scopo è identificare modelli e tendenze nei dati, 
# ad esempio, possiamo osservare che le classi target sono ben separate in alcune coppie di caratteristiche, 
# come 'alcohol' e 'malic_acid'. Questo suggerisce che queste caratteristiche potrebbero essere utili per la classificazione.
#  Inoltre, l'analisi delle componenti principali (PCA) ha mostrato una buona separazione tra le classi target, 
# indicando che la riduzione della dimensionalità potrebbe essere efficace per migliorare le prestazioni del modello.
#  I prossimi passi potrebbero includere la costruzione di modelli di classificazione utilizzando queste caratteristiche 
# e la valutazione delle loro prestazioni.

plt.figure(figsize=(18, 18))
axes = pd.plotting.scatter_matrix(
    df.drop('target', axis=1),
    c=df['target'],
    cmap='viridis',
    diagonal='hist',
    figsize=(18, 18)
)
"""
scatter_matrix: crea una matrice di grafici a dispersione per tutte le coppie di feature.

Diagonale: istogrammi delle singole feature.

Colore: target.

Serve per vedere pattern tra tutte le coppie di variabili.
"""
# Ruota etichette assi
for ax in axes.flatten():
    ax.xaxis.label.set_rotation(45)
    ax.yaxis.label.set_rotation(0)
    ax.yaxis.labelpad = 15
    ax.xaxis.labelpad = 15
"""
Ruota le etichette degli assi per renderle leggibili."""

plt.subplots_adjust(
    left=0.05,
    right=0.95,
    bottom=0.05,
    top=0.95,
    wspace=0.3,
    hspace=0.3
)
plt.suptitle('Matrice di dispersione multivariata', y=1.02, fontsize=16)
plt.show()

"""
Aggiusta spazi tra subplot.

Aggiunge un titolo generale.

Mostra la figura.
"""
#indentifichiamo modelli e tendenze nei dati, ad esempio, possiamo osservare che le classi target sono ben separate in alcune coppie di caratteristiche, 
# come 'alcohol' e 'malic_acid'. Questo suggerisce che queste caratteristiche potrebbero essere utili per la classificazione.
df['alcohol'].hist(bins=20)
plt.title('Distribuzione dell\'alcol')
plt.xlabel('Alcol')
plt.ylabel('Frequenza')
plt.show()

"""
Istogrammi separati per alcohol, malic_acid, color_intensity.

Servono per capire la distribuzione di ogni feature."""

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
"""
PCA: trova combinazioni lineari delle feature che spiegano più varianza.

n_components=2: riduci tutte le feature a 2 componenti principali.

fit_transform: impara le componenti e trasforma i dati.
Grafico delle prime due componenti.

Colore = classe.

Serve per vedere se le classi sono separabili in uno spazio ridotto a 2 dimensioni.
"""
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
Testo descrittivo che riassume:

    separazione tra classi

    utilità di alcune feature

    efficacia della PCA

    idea di costruire modelli di classificazione."""

# Dividi il dataset in training e test set
X = df.drop('target', axis=1)
y = df['target']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Costruisci una pipeline di preprocessing e classificazione
numeric_features = X.select_dtypes(include=['float64', 'int64']).columns
numeric_transformer = StandardScaler()  
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features)
    ]
)   

pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', DecisionTreeClassifier(random_state=42))
])
# Addestra il modello
pipeline.fit(X_train, y_train)  
# Fai previsioni sul test set
y_pred = pipeline.predict(X_test)
# Valuta le prestazioni del modello
accuracy = accuracy_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)
class_report = classification_report(y_test, y_pred)
print(f'Accuracy: {accuracy:.2f}')
print('Confusion Matrix:')
print(conf_matrix)
print('Classification Report:')
print(class_report)

"""
    Divido il dataset in train/test mantenendo la proporzione delle classi.

    Preparo un preprocessing che standardizza tutte le feature numeriche.

    Creo una pipeline che applica preprocessing + modello DecisionTree.

    Addestro il modello sui dati di training.

    Predico sui dati di test.

    Valuto il modello con accuracy, confusion matrix e classification report.

"""