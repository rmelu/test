-- =========================
-- Dimensione DATA
-- =========================
CREATE TABLE dim_data (
    data_sk SERIAL PRIMARY KEY,
    data DATE UNIQUE,
    anno INT,
    mese INT,
    giorno INT NOT NULL,
    trimestre INT,
    mese_nome TEXT,
    giorno_settimana TEXT,
    giorno_anno INT
);

INSERT INTO dim_data (data, anno, mese, giorno, trimestre, mese_nome, giorno_settimana, giorno_anno)
SELECT
    d,
    EXTRACT(YEAR FROM d),
    EXTRACT(MONTH FROM d),
    EXTRACT(DAY FROM d),
    EXTRACT(QUARTER FROM d),
    TO_CHAR(d, 'Month'),
    TO_CHAR(d, 'Day'),
    EXTRACT(DOY FROM d)
FROM generate_series('2000-01-01'::date, '2026-12-31'::date, '1 day'::interval) AS d;


-- =========================
-- Dimensione CLIENTE
-- =========================
CREATE TABLE dim_cliente (
    cliente_sk SERIAL PRIMARY KEY,
    cliente_id INT UNIQUE,
    nome TEXT,
    cognome TEXT,
    citta TEXT,
    regione TEXT,
    data_nascita DATE,
    eta INT,
    fascia_eta TEXT
);

INSERT INTO dim_cliente (cliente_id, nome, cognome, citta, regione)
SELECT cliente_id, nome, cognome, citta, regione
FROM dblink(
   'dbname=techstore user=postgres password=postgres',
   'SELECT cliente_id, nome, cognome, citta, regione FROM clienti'
) AS t(cliente_id INT, nome TEXT, cognome TEXT, citta TEXT, regione TEXT);

-- Aggiunta dati sintetici per età e fascia
UPDATE dim_cliente
SET data_nascita = DATE '1942-01-01' + (random() * 23725)::int;

UPDATE dim_cliente
SET eta = EXTRACT(YEAR FROM age(CURRENT_DATE, data_nascita));

UPDATE dim_cliente
SET fascia_eta = CASE
    WHEN eta < 25 THEN '18-24'
    WHEN eta BETWEEN 25 AND 39 THEN '25-39'
    WHEN eta BETWEEN 40 AND 59 THEN '40-59'
    ELSE '60+'
END;


-- =========================
-- Dimensione PRODOTTO
-- =========================
CREATE TABLE dim_prodotto (
   prodotto_sk SERIAL PRIMARY KEY,
   product_id INT UNIQUE,
   nome TEXT,
   categoria TEXT,
   marca TEXT,
   prezzo NUMERIC,
   costo NUMERIC,
   quantita_stock INT
);

INSERT INTO dim_prodotto (product_id, nome, categoria, marca)
SELECT prodotto_id, nome, categoria, marca
FROM dblink(
   'dbname=techstore user=postgres password=postgres',
   'SELECT prodotto_id, nome, categoria, marca FROM prodotti'
) AS t(prodotto_id INT, nome TEXT, categoria TEXT, marca TEXT);

-- Aggiornamento dei valori economici
UPDATE dim_prodotto dp
SET prezzo = p.prezzo,
    costo = p.costo,
    quantita_stock = p.quantita_stock
FROM dblink(
   'dbname=techstore user=postgres password=postgres',
   'SELECT prodotto_id, prezzo, costo, quantita_stock FROM prodotti'
) AS p(prodotto_id INT, prezzo NUMERIC, costo NUMERIC, quantita_stock INT)
WHERE dp.product_id = p.prodotto_id;


-- =========================
-- Dimensione SPEDIZIONE
-- =========================
CREATE TABLE dim_spedizione (
   spedizione_sk SERIAL PRIMARY KEY,
   spedizione_id INT UNIQUE,
   corriere TEXT,
   costo NUMERIC(10,2),
   data_spedizione DATE,
   data_consegna DATE,
   tempo_consegna_giorni INT,
   fascia_tempo_consegna TEXT
);

INSERT INTO dim_spedizione (spedizione_id, corriere, costo, data_spedizione, data_consegna)
SELECT s.spedizione_id, s.corriere, s.costo_spedizione, s.data_spedizione, s.data_consegna
FROM dblink(
   'dbname=techstore user=postgres password=postgres',
   'SELECT spedizione_id, corriere, costo_spedizione, data_spedizione, data_consegna FROM spedizioni'
) AS s(spedizione_id INT, corriere TEXT, costo NUMERIC, data_spedizione DATE, data_consegna DATE);

UPDATE dim_spedizione
SET tempo_consegna_giorni = data_consegna - data_spedizione;

UPDATE dim_spedizione
SET fascia_tempo_consegna = CASE
    WHEN tempo_consegna_giorni <= 2 THEN '1-2 giorni'
    WHEN tempo_consegna_giorni BETWEEN 3 AND 5 THEN '3-5 giorni'
    WHEN tempo_consegna_giorni BETWEEN 6 AND 10 THEN '6-10 giorni'
    ELSE '10+ giorni'
END;


-- =========================
-- FACT VENDITE
-- =========================
CREATE TABLE fact_vendite (
    vendita_sk SERIAL PRIMARY KEY,
    cliente_sk INT REFERENCES dim_cliente(cliente_sk),
    prodotto_sk INT REFERENCES dim_prodotto(prodotto_sk),
    data_sk INT REFERENCES dim_data(data_sk),
    spedizione_sk INT REFERENCES dim_spedizione(spedizione_sk),
    quantita INT,
    ordine_id INT,
    prezzo_unitario NUMERIC(10,2),
    sconto NUMERIC(5,2),
    ricavi NUMERIC(12,2)
);

WITH oltp AS (
    SELECT *
    FROM dblink(
        'dbname=techstore user=postgres password=postgres',
        $$SELECT o.ordine_id,
                 o.cliente_id,
                 od.prodotto_id,
                 od.quantita,
                 od.prezzo_unitario,
                 od.sconto,
                 o.data_ordine,
                 o.spedizione_id
          FROM ordini o
          JOIN dettagli_ordini od ON o.ordine_id = od.ordine_id$$
    ) AS t(
        ordine_id INT,
        cliente_id INT,
        prodotto_id INT,
        quantita INT,
        prezzo_unitario NUMERIC,
        sconto NUMERIC,
        data_ordine DATE,
        spedizione_id INT
    )
)
INSERT INTO fact_vendite (cliente_sk, prodotto_sk, data_sk, spedizione_sk, quantita, ordine_id, prezzo_unitario, sconto, ricavi)
SELECT
    dc.cliente_sk,
    dp.prodotto_sk,
    dd.data_sk,
    ds.spedizione_sk,
    o.quantita,
    o.ordine_id,
    o.prezzo_unitario,
    o.sconto,
    (o.quantita * o.prezzo_unitario * (1 - o.sconto/100.0)) AS ricavi
FROM oltp o
JOIN dim_cliente   dc ON dc.cliente_id   = o.cliente_id
JOIN dim_prodotto  dp ON dp.product_id   = o.prodotto_id
JOIN dim_data      dd ON dd.data         = o.data_ordine
JOIN dim_spedizione ds ON ds.spedizione_id = o.spedizione_id;


-- =========================
-- Query di controllo
-- =========================
SELECT * FROM dim_data WHERE data = '2024-02-29';
SELECT * FROM dim_data WHERE anno = 2020 AND mese = 2 AND giorno = 29;
SELECT * FROM dim_cliente WHERE eta BETWEEN 30 AND 35;
SELECT * FROM dim_prodotto WHERE marca = 'TechBrand' LIMIT 5;
SELECT * FROM dim_spedizione WHERE fascia_tempo_consegna = '3-5 giorni';
SELECT * FROM fact_vendite WHERE ricavi > 1000 ORDER BY ricavi DESC LIMIT 10;       
-- Fine del file Dim_data.sql










