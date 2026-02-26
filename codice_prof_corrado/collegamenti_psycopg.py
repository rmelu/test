import psycopg
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Connessione al database OLTP
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="techstore",
    user="postgres",
    password="postgres"
)
print("connessione ok")

# Query: numero di prodotti per categoria
query = """
SELECT c.nome_categoria AS categoria_prodotto, COUNT(*) AS n
FROM prodotti p
JOIN categorie c ON p.categoria_id = c.categoria_id
GROUP BY c.nome_categoria;
"""

# Carico i dati in un DataFrame
df = pd.read_sql(query, conn)

# Calcolo la probabilità (frequenza relativa)
df["prob"] = df["n"] / df["n"].sum()
print(df)

# Visualizzazione con Seaborn
plt.figure(figsize=(8,5))
sns.barplot(data=df, x="categoria_prodotto", y="prob")
plt.title("Distribuzione delle categorie di prodotto")
plt.ylabel("Probabilità")
plt.xlabel("Categoria prodotto")
plt.show()
