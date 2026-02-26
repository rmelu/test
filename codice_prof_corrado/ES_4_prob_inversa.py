# devi prima creare il tuo df
query = """SELECT cl.fascia_eta,
       c.nome_categoria AS categoria_prodotto,
       COUNT(*) AS n
FROM clienti cl
JOIN ordini o ON cl.cliente_id = o.cliente_id
JOIN dettagli_ordini d ON o.ordine_id = d.ordine_id
JOIN prodotti p ON d.prodotto_id = p.prodotto_id
JOIN categorie c ON p.categoria_id = c.categoria_id
GROUP BY cl.fascia_eta, c.nome_categoria
ORDER BY cl.fascia_eta, n DESC; 

"""



df=pd.read_sql(query, conn)


# Costruisco una tabella pivot: righe = segmento/fascia, colonne = categoria
pivot = pd.pivot_table(df, values="n", index="segmento", columns="categoria_prodotto", fill_value=0)

# Seleziono la riga corrispondente al segmento/fascia desiderata
riga = pivot.loc["18-25"]   # oppure "Gold", "Silver", ecc. a seconda dei valori reali

# Totale per quella fascia
total_18_25 = riga.sum()

# Probabilità condizionata
prob_condizionata = riga / total_18_25

# Probabilità specifica per Laptop
p_laptop = prob_condizionata["smartphon"]   # attenzione al nome esatto
print(f"P(smartphon | fascia_eta=18-25) = {p_laptop}")



import psycopg
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
# Connessione al database OLTP
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="techstore_dw",
    user="postgres",
    password="postgres"
)   


