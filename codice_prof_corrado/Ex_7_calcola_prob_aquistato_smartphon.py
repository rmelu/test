import psycopg
import pandas as pd

# Connessione al database OLTP (techstore)
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="techstore",   # OLTP
    user="postgres",
    password="postgres"
)
print("connessione ok")

# Query corretta con i nomi delle colonne reali
query = """
SELECT c.segmento, p.nome_prodotto
FROM ordini o
JOIN clienti c ON o.cliente_id = c.cliente_id
JOIN dettagli_ordini d ON o.ordine_id = d.ordine_id
JOIN prodotti p ON d.prodotto_id = p.prodotto_id;
"""
# Carico i dati in un DataFrame
df = pd.read_sql(query, conn)

# --- Calcolo delle probabilità ---
total_acquisti = len(df)
acquisti_smartphone = len(df[df["nome_prodotto"].str.contains("smartphone", case=False, na=False)])
prob_smartphone = acquisti_smartphone / total_acquisti  
print(f"P(acquistato smartphone) = {prob_smartphone}")
# Chiudo la connessione
conn.close()