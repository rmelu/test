from sqlalchemy import create_engine
import pandas as pd
import matplotlib.pyplot as plt

# Connessione al database PostgreSQL
engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5434/cielo_1")

# Leggi le tabelle
df_aeroporto = pd.read_sql("SELECT * FROM aeroporto", engine)
df_compagnia = pd.read_sql("SELECT * FROM compagnia", engine)
df_volo = pd.read_sql("SELECT * FROM volo", engine)
df_luogoaeroporto = pd.read_sql("SELECT * FROM luogoaeroporto", engine)
df_arrpart = pd.read_sql("SELECT * FROM arrpart", engine)

print(df_aeroporto)
print(df_compagnia)
print(df_volo)
print(df_luogoaeroporto)
print(df_arrpart)

# Query personalizzata: voli con durata > 500 minuti
df_voli = pd.read_sql("SELECT * FROM volo WHERE durataMinuti > 500", engine)

# Pulizia
df_voli = df_voli.dropna()
df_voli = df_voli.rename(columns={"durataminuti": "durata_minuti"})
df_voli["durata_ore"] = df_voli["durata_minuti"] / 60

# Durata media per compagnia
print(df_voli.groupby("comp")["durata_ore"].mean())

# Stampa DataFrame pulito
print(df_voli)

# Conteggio voli filtrati per compagnia
conteggio_voli = df_voli.groupby("comp")["codice"].count()

# Grafico a barre con etichette
#conteggio_voli.plot(kind="area", color="darkviolet", alpha=0.5)
#ax = conteggio_voli.plot(kind="line", color="darkviolet")

plt.bar(conteggio_voli.index, conteggio_voli.values, color="darkviolet", alpha=0.7)
plt.title("Numero di voli (durata > 500 min) per compagnia")
plt.xlabel("Compagnia")
plt.ylabel("Numero di voli")

# Etichette sopra le barre
for i, v in enumerate(conteggio_voli):
    plt.text(i, v + 0.2, str(v), ha="center")

plt.show()


##4B0082")  # Indigo, viola scuro
#4B0082")  # Indigo, viola scuro
#color=(0.3, 0, 0.3))  # viola scuro personalizzato
#color="#4B0082")  # Indigo, viola scuro