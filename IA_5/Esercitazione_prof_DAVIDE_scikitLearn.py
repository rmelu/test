"""from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score"""

from sklearn.metrics import accuracy_score
from sklearn.datasets import load_breast_cancer #serve per caricare un dataset di esempio 
# Carica il dataset del cancro al seno 
# come fa a caricare il data set? Lo scarica da internet o è già presente nella libreria?
from sklearn.model_selection import train_test_split 
# Serve per dividere il dataset in training e test set 
# ovvero in dati per addestrare il modello e dati per testare il modello
import pandas as pd
# Serve per manipolare i dati in modo più semplice e veloce

data = load_breast_cancer()
# Carica il dataset del cancro al seno e lo assegna alla variabile data
X = data.data
# Assegna le caratteristiche del dataset alla variabile X
y = data.target
# Assegna le etichette del dataset alla variabile y

print(f"Dimensione del dataset: {X.shape}")
# Stampa la dimensione del dataset, ovvero il numero di campioni e il numero

print(f"classi: {data.target_names}")
print(f"Distribuzione delle classi: {pd.Series(y).value_counts().to_dict()}")
# Stampa la distribuzione delle classi, ovvero il numero di campioni per ogni classe
# La funzione value_counts() conta il numero di occorrenze di ogni classe e to_dict() converte il risultato in un dizionario    

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
#cosa fa statyfiy=y? serve per garantire che la distribuzione delle classi sia simile sia
#  nel training set che nel test set, in modo da evitare problemi di sbilanciamento 
# delle classi durante l'addestramento e la valutazione del modello.   

# Divide il dataset in training e test set, con una proporzione del 20% 
# per il test set e una random state per garantire la riproducibilità dei risultati

print(f"Train: {X_train.shape[0]} campioni")
print(f"Test: {X_test.shape[0]} campioni")
# Stampa il numero di campioni nel training e test set  
#cosa fare questo codice? 
#serve per preparare i dati per l'addestramento del modello di machine learning, 
# in questo caso un modello di classificazione per il cancro al seno.    

#################################################################################################
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix, roc_auc_score, roc_curve, precision_recall_curve, auc)

dt = DecisionTreeClassifier(
    max_depth=4,
    criterion="gini",
    min_samples_leaf=5,
    random_state=42
)

#addestramento
dt.fit(X_train, y_train)
#valutazione
y_pred = dt.predict(X_test)
accuracy = accuracy_score(y_test, y_pred) # cosa fa accuracy_score? serve per calcolare l'accuratezza del modello, 
#ovvero la proporzione di campioni correttamente classificati rispetto al totale dei campioni nel test set.
y_prob = dt.predict_proba(X_test)[:, 1]
accuracy = accuracy_score(y_test, y_pred) # cosa fa accuracy_score? serve per calcolare l'accuratezza del modello,
#ovvero la proporzione di campioni correttamente classificati rispetto al totale dei campioni nel test set.

print("Prime 5 predizioni:", y_pred[:5])
print("Accuratezza del modello:", accuracy) # in genere si fa dopo ma in questo contesto lo scrivo subito dopo le predizioni per mostrare i risultati insieme
# Stampa le prime 5 predizioni e l'accuratezza del modello

#cosa fare questo codice?
#serve per addestrare un modello di classificazione basato su un albero decisionale, 
# valutare le sue prestazioni e visualizzare le prime 5 predizioni e l'accuratezza del modello.
print("Prime 5 probabilità predette:", y_prob[:5].round(4))
# Stampa le prime 5 probabilità predette per la classe positiva (cancro al seno) arrotondate a 4 decimali
#cosa fare questo codice?
print("type(dt)")


#perche prima facciamo le predizioni e poi calcoliamo l'accuratezza?
#perché l'accuratezza si calcola confrontando le predizioni del modello con le etichette reali del test set, 
# quindi è necessario prima ottenere le predizioni per poter poi calcolare l'accuratezza.



import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import plot_tree

# Carica il dataset del cancro al seno
data = load_breast_cancer()
X, y = data.data, data.target
# Dividi il dataset in training e test set
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
# Inizializza i modelli
bagging_model = RandomForestClassifier(n_estimators=100, random_state=42)
boosting_model = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, random_state=42) 
# cose gradiente boosting? è un algoritmo di ensemble che combina più modelli deboli (come alberi decisionali) 
# in un modello forte, migliorando le prestazioni complessive del modello. Funziona addestrando iterativamente i modelli deboli, 
# dove ogni modello successivo cerca di correggere gli errori del modello

# Addestra i modelli
tree_model = DecisionTreeClassifier(max_depth=4, random_state=42)
tree_model.fit(X_train, y_train)


# Addestra il modello di albero decisionale
bagging_scores = cross_val_score(bagging_model, X_train, y_train, cv=5) 
#cross validation 5 vuol dire che il dataset di training viene suddiviso in 5 parti, e il modello viene addestrato 5 volte,
boosting_scores = cross_val_score(boosting_model, X_train, y_train, cv=5)
tree_scores = cross_val_score(tree_model, X_train, y_train, cv=5)
# Stampa i risultati
print(f"Acuratezza del modello decision tre: {tree_scores.mean():.4f}")
print(f"Acuratezza del modello bagging: {bagging_scores.mean():.4f}")
print(f"Acuratezza del modello boosting: {boosting_scores.mean():.4f}")
# Visualizza l'albero decisionale
plt.figure(figsize=(12, 8))
plot_tree(tree_model, filled=True, feature_names=data.feature_names, class_names=data.target_names)
plt.title("Albero Decisionale")
plt.show()  