import pandas as pd
import numpy as np

csv_clean_path: str = "../dati/SomeMusicAlbum.csv"
df = pd.read_csv(csv_clean_path)
print(df.head())

import pandas as pd

# Esercizio 1: Carica il CSV in un DataFrame
# Task: Leggi i dati del file CSV fornito in un Pandas DataFrame e visualizza le prime 3 righe.
print("***ESERCIZIO 1***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
print(df.head(3))
#print(df.tail(5)) #eventualmente se hai bisogno di stampare le ultime 5 righe usa tail()
print("****************\n")

 
### Esercizio 2: Mostra informazioni di base sul DataFrame 
### Task: Mostra il numero di righe, colonne e tipi di dati per ogni colonna 
### Soluzione:
print("***ESERCIZIO 2***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
print("Numero di righe e colonne:", df.shape)
print("\n")
print("Tipi di dati per ogni colonna:")
print(df.dtypes)
print("*****************"+"\n")
 

### Esercizio 3: Filtra gli album per genere
### Task: Crea un nuovo DataFrame contenente solo gli album con "rock" nella colonna 'Genre'
### Soluzione:
print("***ESERCIZIO 3***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
rock_albums = df[df['Genre'].str.contains('rock', case=False)]
print(rock_albums)  
print("*****************"+"\n")


## Esercizio 4: Trova gli album pubblicati dopo il 1980
## Task: Filtra gli album pubblicati dopo il 1980 e visualizza solo le colonne 'Artist', 'Album' e 'Released'
## Soluzione:
print("***ESERCIZIO 4***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
albums_after_1980 = df[df['Released'] > 1980][['Artist', 'Album', 'Released']]
print(albums_after_1980)    
print("*****************"+"\n")


### Esercizio 5: Calcola la media delle valutazioni
### Task: Calcola la media della colonna 'Rating' per tutti gli album
### Soluzione:
print("***ESERCIZIO 5***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
average_rating = df['Rating'].mean()
print("La valutazione media degli album è:", average_rating)
print("*****************"+"\n")


### Esercizio 6: Trova l'album più lungo e il più breve
### Task: Identifica l'album con la durata massima e minima nella colonna 'Length' e visualizza i suoi dettagli
### Soluzione:
print("***ESERCIZIO 6***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
longest_album = df.loc[df['Length'].idxmax()] #indxmax() restituisce l'indice della riga con il valore massimo
shortest_album = df.loc[df['Length'].idxmin()]
print("Album più lungo:")
print(longest_album) #logest_album è una serie pandas che rappresenta la riga dell'album più lungo
print("\nAlbum più breve:")
print(shortest_album)   #shortest_album è una serie pandas che rappresenta la riga dell'album più breve

print("*****************"+"\n")
 
### NON FARE
### Esercizio 7: Elenco generi unici
### Task: Estrai e stampa tutti i generi unici nel dataset (dividendo i generi combinati come "pop, rock")
### Soluzione:
print("***ESERCIZIO 7***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
unique_genres = set()
for genres in df['Genre'].dropna():
    for genre in genres.split(','):
        unique_genres.add(genre.strip().lower())
print("Generi unici nel dataset:")
for genre in unique_genres:
    print(genre)
print("*****************"+"\n")

### Esercizio 8: Confronta le vendite con vendite dichiarate
### Task: Aggiungi una nuova colonna 'Sales_Difference' che mostri la differenza tra 'Claimed Sales' e 'Music Recording Sales'
### Soluzione:
print("***ESERCIZIO 8***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
df['Sales_Difference'] = df['Claimed Sales (millions)'] - df['Music Recording Sales (millions)']
print(df[['Album', 'Sales_Difference']])
print("*****************"+"\n")

### Esercizio 9: Trova gli album colonna sonora
### Task: Elenca tutti gli album contrassegnati come 'Soundtrack' (dove la colonna è "Y")
### Soluzione:
print("***ESERCIZIO 9***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
soundtrack_albums = df[df['Soundtrack'] == 'Y']
print(soundtrack_albums)    
print("*****************"+"\n")

### Esercizio 10: Salva i dati filtrati in un file CSV
### Task: Salva tutti gli album con una valutazione (Rating) ≥ 9 in un nuovo file CSV
### Soluzione:
print("***ESERCIZIO 10***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
high_rating_albums = df[df['Rating'] >= 9]
high_rating_albums.to_csv('../dati/high_rating_albums.csv', index=False)
print("Album con valutazione >= 9 salvati in 'high_rating_albums.csv'")

print("******************"+"\n")

### NON FARE  
### Esercizio 11: Conta gli album per genere
### Task:Conta quanti album appartengono a ogni genere unico (dividendo generi combinati come "pop, rock")
### Soluzione:  
print("***ESERCIZIO 11***") 
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
genre_counts = {}
for genres in df['Genre'].dropna():
    for genre in genres.split(','):
        genre = genre.strip().lower()
        genre_counts[genre] = genre_counts.get(genre, 0) + 1
print("Conteggio album per genere:")
for genre, count in genre_counts.items():
    print(f"{genre}: {count}")  

print("******************"+"\n")

### Esercizio 12: Trova l'album con la maggior differenza tra vendite e vendite dichiarate
### Task: Identifica l'album con la maggiore differenza tra 'Claimed Sales' e 'Music Recording Sales' e visualizza i suoi dettagli
### Soluzione:  
print("***ESERCIZIO 12***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
df['Sales_Difference'] = (df['Claimed Sales (millions)'] - df['Music Recording Sales (millions)']).abs()
max_diff_album = df.loc[df['Sales_Difference'].idxmax()]
print("Album con la maggiore differenza tra vendite dichiarate e vendite reali:")
print(max_diff_album)
print("******************\n")

### Esercizio 13: Filtra gli album per generi multipli
### Task: Crea un nuovo DataFrame contenente gli album che includono entrambi "rock" e "pop" nella colonna 'Genre'
### Soluzione:**  
print("***ESERCIZIO 13***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
rock_pop_albums = df[df['Genre'].str.contains('rock', case=False, na=False) &  df['Genre'].str.contains('pop', case=False, na=False)]        
print(rock_pop_albums)  

print("******************"+"\n")

### NON FARE    
### Esercizio 14: Calcola la durata media per genere
### Task: Calcola la media della durata (in minuti) degli album per ogni genere (dividendo generi combinati)
### Soluzione:  
print("***ESERCIZIO 14***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')

# Funzione per convertire la durata (stringa) in minuti
def to_minutes(time_str):
    parts = time_str.split(':')
    if len(parts) == 3:  # formato h:m:s
        h, m, s = map(int, parts)
        return h*60 + m + s/60
    elif len(parts) == 2:  # formato m:s
        m, s = map(int, parts)
        return m + s/60
    return None

genre_durations = {}
genre_counts = {}

for index, row in df.iterrows():
    genres = row['Genre']
    length = row['Length']
    if pd.isna(genres) or pd.isna(length):
        continue
    minutes = to_minutes(length)   # 🔑 ora la funzione esiste
    if minutes is None:
        continue
    for genre in genres.split(','):
        genre = genre.strip().lower()
        genre_durations[genre] = genre_durations.get(genre, 0) + minutes
        genre_counts[genre] = genre_counts.get(genre, 0) + 1

print("Durata media per genere:")
for genre in genre_durations:
    average_length = genre_durations[genre] / genre_counts[genre]
    print(f"{genre}: {average_length:.2f} minuti")
print("******************\n")


### Esercizio 15: Trova l'album più venduto che non è una colonna sonora
### Task: Identifica l'album con le maggiori 'Music Recording Sales' che non è una colonna sonora
### Soluzione:  
print("***ESERCIZIO 15***")
df = pd.read_csv('../dati/SomeMusicAlbums.csv')
non_soundtrack_albums = df[df['Soundtrack'] != 'Y']
top_selling_non_soundtrack = non_soundtrack_albums.loc[
    non_soundtrack_albums['Music Recording Sales (millions)'].idxmax()
]
print("Album non colonna sonora con le maggiori vendite:")
print(top_selling_non_soundtrack)
print("******************\n")







# from sqlalchemy import create_engine
"""

📌 Perché si fa from sqlalchemy import create_engine

    create_engine è la funzione di SQLAlchemy che serve a creare l’engine, 
cioè l’oggetto che rappresenta il collegamento al database.

result = conn.execute("SELECT * FROM utenti")
for row in result:
    print(row)

""" 
# from sqlalchemy.orm import sessionmaker
# import pandas as pd
# import matplotlib.pyplot as plt   
# import numpy as np
# import seaborn as sns
# from colori import GIALLO
# class DataPipeline:
#     def __init__(self):
#         self.csv_path = "../dati/raw_data.csv"
#         self.clean_csv_path = "../dati/clean_data.csv"
#         self.output_plot = "../visual/scatter_plot.png"       
#     def caricamento_dati(self) -> pd.DataFrame:
#         print(f"{BLU}Caricamento dati da: {self.csv_path}")
#         df = pd.read_csv(self.csv_path)
#         print(f"{VERDE}Dati caricati: {df.shape}")
#         return df
#     def pulizia_dati(self, df: pd.DataFrame) -> pd.DataFrame:
#         print(f"{BLU}Pulizia dati in corso...")
#         df = df.dropna()
#         df = df.drop_duplicates()
#         print(f"{VERDE}Dati puliti: {df.shape}")
#         return df
#     def visualizzazione_dati(self, df: pd.DataFrame):         
#         print(f"{BLU}Creazione visualizzazione dati...")
#         plt.figure(figsize=(10, 6))
#         plt.scatter(df['screen_time_hours'], df['math_score'], c='blue', alpha=0.5)
#         plt.title('Screen Time vs Math Score')
#         plt.xlabel('Screen Time Hours')
#         plt.ylabel('Math Score')
#         plt.savefig(self.output_plot)
#         print(f"{VERDE}Visualizzazione salvata in: {self.output_plot}")
#     def esegui_pipeline(self) -> pd.DataFrame:
#         raw_df = self.caricamento_dati()
#         clean_df = self.pulizia_dati(raw_df)
#         self.visualizzazione_dati(clean_df)
#         return clean_df               
# pipeline = DataPipeline()
# pipeline.esegui_pipeline()    
#         """Esegue l'intera pipeline di dati."""
#         raw_df = self.caricamento_dati()
#         print(" Letti dati da un file csv")
#         clean_df = self.preprocessamento_dati(raw_df)
#         print(" Pulizia dati completata")
#         self.visualizzazione_dati(clean_df)
#         print(f"{GIALLO} Visualizzazione dati completata")
#         #print(clean_df.columns)              
#         plt.xlabel('Screen Time Hours')
#         plt.ylabel('Math Score')
#         plt.title('Screen Time hours vs Math Score')
#         plt.legend()
#         plt.savefig(self.output_plot)
#         plt.close()
#         #visualizzazione dati
#         #plt.figure(figsize=(10,6))               
#         #plt.title('Screen Time hours vs Math Score')
#         #sns.scatterplot(data=df, x='screen_time_hours', y='math_score
# , hue='is_healthy')
