import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
import json
from typing import Tuple
import matplotlib.pyplot as plt

# Percorso del file JSON → va in json_path
# Percorso dove salvare il grafico → va in output_plot
# Connessione al database → va in db_uri


class DataSourceConfig:
    """Configurazione sorgenti dati e destinazione output"""
    
    # Connessione al database PostgreSQL
    # Cambia username, password e database se hai valori diversi
    db_uri: str = "postgresql+psycopg://postgres:postgres@localhost:5432/titanic_db"

    # Percorso assoluto al file JSON (assicurati che esista davvero in questa posizione)
    json_path: str = "/home/its/Esercizi_its/IA/test/codice_prof_stefano/lezione1/dati/titanic/titanic_prefs_small.json"

    # Percorso di output per il grafico (la cartella deve esistere)
    output_plot: str = "/home/its/Esercizi_its/IA/test/codice_prof_stefano/lezione1/dati/titanic/plot.png"


class DataPipeline:
    def __init__(self, config: DataSourceConfig):
        self.config = config
        self.data = None
    
    def load_from_database(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Carica dati dai CSV invece che dal database"""
        df1 = pd.read_csv(
            "/home/its/Esercizi_its/IA/test/codice_prof_stefano/lezione1/dati/titanic/passenger_info_small.csv"
        )
        df2 = pd.read_csv(
            "/home/its/Esercizi_its/IA/test/codice_prof_stefano/lezione1/dati/titanic/ticket_info_small.csv"
        )
        return df1, df2
    
    def load_from_json(self) -> pd.DataFrame:
        """Carica dati da un file JSON"""
        return pd.read_json(self.config.json_path)
    
    def merge_data(self, db_df1: pd.DataFrame, db_df2: pd.DataFrame, json_df: pd.DataFrame) -> pd.DataFrame:
        """Aggregazione dati di diverse sorgenti"""
        db_merged = pd.merge(db_df1, db_df2, on='PassengerId')
        return pd.merge(db_merged, json_df, on='PassengerId')
    
    def expand_json_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Parsing ed espansione della colonna JSON di preferenze"""
        df['preferences'] = df['preferences'].apply(json.loads)
        prefs_expanded = pd.json_normalize(df['preferences'])
        return pd.concat([df.drop('preferences', axis=1), prefs_expanded], axis=1)
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Pulizia dei dati"""
        # Riempie i valori mancanti con la media
        df['Age'] = df['Age'].astype(float)
        df['Age'].fillna(df['Age'].mean(), inplace=True)
        df['Fare'] = df['Fare'].astype(float)
        df['Fare'].fillna(df['Fare'].mean(), inplace=True)
        # Corregge errori di scrittura nella colonna Sex
        df['Sex'] = df['Sex'].replace({'mael': 'male', 'femael': 'female'})
        return df
    
    def visualize(self, df: pd.DataFrame) -> None:
        """Crea e salva visualizzazioni"""
        # Raggruppa per ponte preferito
        df_agg_1 = df.groupby('preferred_deck').agg(deck_count=('PassengerId', 'count'))
        # Raggruppa per attività
        df_agg_3 = df.groupby('activity').agg(min_age=('Age', 'min'))

        # Grafico a barre: età minima per attività
        plt.subplot(1, 2, 1)
        plt.bar(x=df_agg_3.index.astype(str), height=df_agg_3['min_age'])
        plt.title('Età minima per attività')
        plt.ylabel('Età')
        plt.xlabel('Attività')

        # Grafico a torta: preferenze ponte
        plt.subplot(1, 2, 2)
        df_agg_1['deck_count'].plot(
            kind='pie',
            autopct='%1.1f%%',   # percentuali
            startangle=90        # angolo iniziale
        )
        plt.title('Preferenze ponte')
        plt.ylabel('')  # rimuove etichetta y

        plt.tight_layout()
        plt.savefig(self.config.output_plot)
        plt.show()

    def run_pipeline(self) -> pd.DataFrame:
        """Esegue la pipeline completa"""
        # Carica dati
        db_df1, db_df2 = self.load_from_database()       
        print("   -Letti dati da due tabelle su db")
        json_df = self.load_from_json()
        print("   -Letti dati da un file JSON")        
        # Preprocessa dati
        merged_df = self.merge_data(db_df1, db_df2, json_df)
        expanded_df = self.expand_json_data(merged_df)
        print("   -Aggregazione ed espansione dati effettuate")
        clean_df = self.clean_data(expanded_df)
        print("   -Pulizia dati completata")        
        # Visualizza risultati
        self.visualize(clean_df)
        print("   -Analisi e visualizzazione dati terminate")          
        self.data = clean_df
        return clean_df
        

# Uso delle classi
if __name__ == "__main__":
    config = DataSourceConfig() 
    pipeline = DataPipeline(config)
    print("Pipeline avviata...")
    final_df = pipeline.run_pipeline()
    print("Pipeline completata con successo!")
    print(final_df.head())
