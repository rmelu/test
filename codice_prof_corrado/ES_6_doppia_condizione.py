import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# Connessione al data warehouse
engine = create_engine("postgresql+psycopg://postgres:postgres@localhost:5432/techstore_dw")
print("Connessione OK")

# Query corretta con i nomi giusti
query = """
SELECT cl.fascia_eta,
       c.nome_categoria AS categoria_prodotto,
       COUNT(*) AS n,
       AVG(p.prezzo) AS prezzo_medio_categoria
FROM public.dim_clienti cl
JOIN public.fact_ordini f ON cl.cliente_id = f.cliente_id
JOIN public.dim_prodotti p ON f.prodotto_id = p.prodotto_id
JOIN public.dim_categorie c ON p.categoria_id = c.categoria_id
GROUP BY cl.fascia_eta, c.nome_categoria
ORDER BY cl.fascia_eta, n DESC;
"""

df = pd.read_sql(query, engine)

# Pivot: righe = fascia_eta, colonne = categoria_prodotto
pivot = pd.pivot_table(
    df,
    values="n",
    index="fascia_eta",
    columns="categoria_prodotto",
    fill_value=0
)

# Probabilità condizionata per fascia 18-25
riga = pivot.loc["18-25"]
total = riga.sum()
prob_condizionata = riga / total

# Trasformo in DataFrame ordinato
prob_df = prob_condizionata.reset_index()
prob_df.columns = ["categoria_prodotto", "probabilità"]
prob_df = prob_df.sort_values("probabilità", ascending=False)

print("Probabilità condizionata per fascia 18-25:")
print(prob_df)

# Creo la fascia di costo basata sul prezzo medio
df["fascia_costo"] = pd.cut(
    df["prezzo_medio_categoria"],
    bins=[0, 300, 800, 2000, float("inf")],
    labels=["basso", "medio", "alto", "molto alto"]
)

print("\nCategorie con fascia di costo:")
print(df[["fascia_eta", "categoria_prodotto", "prezzo_medio_categoria", "fascia_costo"]].head())

# Visualizzazione: distribuzione condizionata per 18-25
plt.figure(figsize=(8, 5))
sns.barplot(x="categoria_prodotto", y="probabilità", data=prob_df)
plt.xticks(rotation=45)
plt.title("Probabilità condizionata per fascia 18-25")
plt.ylabel("Probabilità")
plt.xlabel("Categoria prodotto")
plt.tight_layout()
plt.show()
