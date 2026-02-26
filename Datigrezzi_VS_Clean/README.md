# 📘 README – Ambiente Python/Docker per Analisi Dati

## 🔧 Obiettivo
Questo progetto serve per:
- Collegarsi a un database PostgreSQL (gestito con pgAdmin).
- Pulire ed elaborare dati grezzi con **pandas**.
- Visualizzare grafici con **matplotlib** e **seaborn**.
- Usare **Jupyter Notebook** come interfaccia interattiva.
- Garantire un ambiente coerente sia in locale che in Docker.

---

## 📂 File principali
- **requirements.txt** → contiene tutte le librerie di sistema e di progetto.
- **requirements_project.txt** → contiene solo le librerie principali per l’analisi dati.

---

## 📌 Librerie principali (`requirements_project.txt`)
pandas → manipolazione e pulizia dei dati

sqlalchemy → connessione e gestione del database

psycopg2 → driver PostgreSQL per Python (installato nel container per permettere la connessione)

matplotlib → grafici e visualizzazioni

seaborn → grafici avanzati e statistiche

jupyter → ambiente interattivo per notebook

---

## 🐳 Configurazione Docker


    PostgreSQL

        Utente: postgres

        Password: postgres

        Porta esposta: 5434

        Database: cielo_1

    pgAdmin

        Email di default: admin@pgadmin.org

        Password di default: admin

        Porta esposta: variabile ${PGADMIN_EXPOSED_PORT} (tipicamente 8080)
---
### 📌 Note

        I container sono definiti nel file docker-compose.yaml

        È presente restart: unless-stopped, quindi i servizi ripartono automaticamente al riavvio della VM
---
### 🔗 Connessione

Per collegarti da Python usa sempre:
    engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5434/cielo_1")

---

Per collegarti da terminale (host):

psql -h localhost -p 5434 -U postgres -d cielo_1
Password: postgres