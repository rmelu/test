# Notebook: Preprocessing e Preparazione Dati per il Machine Learning
# Obiettivo: utilizzare il dataset customer_features.csv per creare una pipeline di preprocessing.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display

import seaborn as sns
from datetime import datetime

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

import warnings
warnings.filterwarnings("ignore")

# Caricamento del dataset
try:
    df = pd.read_csv("customer_features.csv")
    print("✅ Dataset caricato con successo!")
    display(df.head())
except FileNotFoundError:
    print("❌ ERRORE: File non trovato. Controlla il percorso del CSV.")

# Feature Engineering e target
df["data_ultimo_ordine"] = pd.to_datetime(df["data_ultimo_ordine"])
df["data_primo_ordine"] = pd.to_datetime(df["data_primo_ordine"])

snapshot_date = df["data_ultimo_ordine"].max() + pd.DateOffset(days=1)

df["recency"] = (snapshot_date - df["data_ultimo_ordine"]).dt.days
df["tenure"] = (snapshot_date - df["data_primo_ordine"]).dt.days

df["is_churn"] = (df["recency"] > 90).astype(int)

print("Distribuzione target:")
print(df["is_churn"].value_counts(normalize=True))
display(df.head())

# Selezione feature e split
numeric_features = [
    "recency", "tenure", "numero_ordini", "fatturato_totale",
    "scontrino_medio", "totale_prodotti_acquistati",
    "num_prodotti_distinti", "num_categorie_distinte"
]

categorical_features = ["regione"]

X = df[numeric_features + categorical_features]
y = df["is_churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Dimensioni X_train:", X_train.shape)
print("Dimensioni X_test:", X_test.shape)

# Pipeline numeriche
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Pipeline categoriche
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

# ColumnTransformer
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# Applicazione preprocessing
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

print("Dimensioni X_train preprocessato:", X_train_processed.shape)
print("Dimensioni X_test preprocessato:", X_test_processed.shape)

# Conversione in DataFrame
X_train_ml = pd.DataFrame(
    X_train_processed.toarray() if hasattr(X_train_processed, "toarray") else X_train_processed
)

display(X_train_ml.head())

# Effetto scaling
plt.figure(figsize=(12,5))
X[numeric_features].boxplot(rot=90)
plt.title("Feature numeriche PRIMA dello scaling")
plt.show()

X_scaled = pd.DataFrame(
    preprocessor.named_transformers_["num"].fit_transform(X_train[numeric_features]),
    columns=numeric_features
)

plt.figure(figsize=(12,5))
X_scaled.boxplot(rot=90)
plt.title("Feature numeriche DOPO lo scaling")
plt.show()

# One-Hot Encoding: nomi colonne
ohe = preprocessor.named_transformers_["cat"]["onehot"]
cat_feature_names = ohe.get_feature_names_out(categorical_features)
print(cat_feature_names)

# Relazione recency vs churn
sns.boxplot(x="is_churn", y="recency", data=df)
plt.title("Recency vs Churn")
plt.show()
