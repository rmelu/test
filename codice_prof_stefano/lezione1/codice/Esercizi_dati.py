import pandas as pd

# Carica i due file
df1 = pd.read_csv('../dati/titanic/passenger_info_small.csv')
df2 = pd.read_csv('../dati/titanic/ticket_info_small.csv')

# Unisci i dati sul PassengerId
df = pd.merge(df1, df2, on='PassengerId')

# Studia il dataframe - Fase pre
# ESERCIZIO 1 
# Task: stampa i tipi del df e le colonne 'Age' ,'Fare', 'Sex' 
#       delle prime 10 ed ultime 5 righe  

print("***ESERCIZIO 1***")
print(df.head(10)[['Age', 'Fare', 'Sex']])
print(df.tail(5)[['Age', 'Fare', 'Sex']])
print("****************\n") 

# Sostituisci valori nulli/assenti con NaN
# ESERCIZIO 2 
print("***ESERCIZIO 2***")
df.replace("?", pd.NA, inplace=True)
print("****************\n")

# Limita gli outliers
# ESERCIZIO 3 
print("***ESERCIZIO 3***")
soglia_max = 80
df.loc[df['Age'] > soglia_max, 'Age'] = soglia_max
print("****************\n")

# Sostituisci NaNs con il valor medio
# ESERCIZIO 4
print("***ESERCIZIO 4***")
df['Age'].fillna(df['Age'].astype(float).mean(), inplace=True)
df['Fare'].fillna(df['Fare'].astype(float).mean(), inplace=True)
print("****************\n")

# Correzione di errori per contenuti standard
# ESERCIZIO 6 
print("***ESERCIZIO 6***")
df['Sex'] = df['Sex'].replace({'mael': 'male', 'femael': 'female'})
print("****************\n") 

# Conversione dei tipi di dato
# ESERCIZIO 7
print("***ESERCIZIO 7***")
df[['Age']] = df[['Age']].astype(float)     
print("****************\n")

# Studia il dataframe - Fase post        
# ESERCIZIO 8 
print("***ESERCIZIO 8***")
print(df.dtypes)
print(df.head(10)[['Age', 'Fare', 'Sex']])        
print(df.tail(5)[['Age', 'Fare', 'Sex']])
print("****************\n")
