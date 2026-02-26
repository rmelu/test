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

#probabilita condizionata p(laptop | 18-25)
# Query: numero di prodotti laptop per fascia di età 18-25
#esercizio probabilita condizionata p(categoria|fascia_eta)
#seleziono la riga corrispondente alla fascia di eta desiderata
#in questo esempio consideriamo la facsia da 18-25

#le tabelle che ci sono, sono clienti, dettagli_ordini, ordini, pagamenti, prodotti, spedizioni
# in  base a quetso fai la tua query  la probabilita condizionata



# Query per probabilità condizionata
query = """
SELECT cl.segmento,
       c.nome_categoria AS categoria_prodotto,
       COUNT(*) AS n
FROM clienti cl
JOIN ordini o ON cl.cliente_id = o.cliente_id
JOIN dettagli_ordini d ON o.ordine_id = d.ordine_id
JOIN prodotti p ON d.prodotto_id = p.prodotto_id
JOIN categorie c ON p.categoria_id = c.categoria_id
GROUP BY cl.segmento, c.nome_categoria
ORDER BY cl.segmento, n DESC;
"""

# Carico i dati in un DataFrame
df = pd.read_sql(query, conn)

# Ora df esiste e puoi costruire la pivot
pivot = pd.pivot_table(df, values="n", index="segmento", columns="categoria_prodotto", fill_value=0)

# Seleziono un segmento reale (es. "Gold")
riga = pivot.loc["Gold"]

total_gold = riga.sum()
prob_condizionata = riga / total_gold

p_laptop = prob_condizionata["Laptop"]
print(f"P(Laptop | segmento=Gold) = {p_laptop}")


# Costruisco una tabella pivot: righe = segmento/fascia, colonne = categoria
pivot = pd.pivot_table(df, values="n", index="segmento", columns="categoria_prodotto", fill_value=0)

# Seleziono la riga corrispondente al segmento/fascia desiderata
riga = pivot.loc["18-25"]   # oppure "Gold", "Silver", ecc. a seconda dei valori reali

# Totale per quella fascia
total_18_25 = riga.sum()

# Probabilità condizionata
prob_condizionata = riga / total_18_25

# Probabilità specifica per Laptop
p_laptop = prob_condizionata["Laptop"]   # attenzione al nome esatto
print(f"P(Laptop | fascia_eta=18-25) = {p_laptop}")
