import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

class DataSourceConfig:
    """Configurazione sorgenti dati e destinazione output"""

    # URL remoto del dataset autos (UCI)
    remote_url: str = "https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"

    # Connessione al database PostgreSQL
    # 👉 Usa 'localhost' se hai PostgreSQL installato sul sistema
    # 👉 Usa il nome esatto del servizio se sei in Docker (es. 'its_postgresql')
    db_uri: str = "postgresql+psycopg://postgres:postgres@its_postgresql:5432/auto_db"


    # Percorsi corretti ai file
    csv_path: str = "../dati/autos/auto.csv"
    csv_clean_path: str = "../dati/autos/auto_clean.csv"
    output_plot: str = "../visual/autos/plot.png"

class DataPipeline:
    def __init__(self, config: DataSourceConfig):
        self.config = config
        self.data = None
        
    def load_from_remote(self) -> pd.DataFrame:
        headers = ["symboling","normalized-losses","make","fuel-type","aspiration", "num-of-doors","body-style",
                  "drive-wheels","engine-location","wheel-base", "length","width","height","curb-weight","engine-type",
                  "num-of-cylinders", "engine-size","fuel-system","bore","stroke","compression-ratio","horsepower",
                  "peak-rpm","city-mpg","highway-mpg","price"]
        return pd.read_csv(self.config.remote_url, names=headers)
    
    def save_on_csv(self, df: pd.DataFrame) -> None:
        df.to_csv(self.config.csv_path, index=False)    
        
    def save_clean_on_csv(self, df: pd.DataFrame) -> None:
        df.to_csv(self.config.csv_clean_path, index=False)    
    
    def store_on_database(self, df: pd.DataFrame) -> None:
        table_name = "auto_info"
        engine = create_engine(self.config.db_uri)
        try:
            with engine.begin() as conn:
                df.to_sql(table_name, con=conn, if_exists='replace', index=False)
            print("   -Dati scritti nella tabella auto_info su db")
        except SQLAlchemyError as e:
            print(f"Errore di scrittura in database: {e}")
        finally:
            engine.dispose()
        
    def load_from_database(self) -> pd.DataFrame:
        query_def = "SELECT * FROM public.auto_info"        
        engine = create_engine(self.config.db_uri)
        try:
            with engine.connect() as conn:
                df = pd.read_sql_query(text(query_def), con=conn)
        except SQLAlchemyError as e:
            print(f"Errore di lettura da database: {e}")
            df = pd.DataFrame() 
        finally:
            engine.dispose()
        return df

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        if df.empty:
            print("   -Attenzione: dataframe vuoto, impossibile pulire i dati")
            return df

        df.replace("?", np.nan, inplace=True)
        if "normalized-losses" in df.columns:
            avg = df["normalized-losses"].astype("float").mean(axis=0)
            df["normalized-losses"] = df["normalized-losses"].replace(np.nan, avg)
        if "num-of-doors" in df.columns:
            df["num-of-doors"] = df["num-of-doors"].replace(np.nan, df['num-of-doors'].value_counts().idxmax())
        if "price" in df.columns:
            df.dropna(subset=["price"], axis=0, inplace=True)
        df.reset_index(drop=True, inplace=True)
        df = df.convert_dtypes()
        if "normalized-losses" in df.columns:
            df[["normalized-losses"]] = df[["normalized-losses"]].astype("int")
        if "price" in df.columns:
            df[["price"]] = df[["price"]].astype("float")
        if "peak-rpm" in df.columns:
            df[["peak-rpm"]] = df[["peak-rpm"]].astype("float")
        if "make" in df.columns:
            df['make'] = df['make'].replace({'alfa-romero': 'alfa-romeo', 'peugot': 'peugeot'})
        self.save_clean_on_csv(df)
        return df

    def visualize(self, df: pd.DataFrame) -> None:
        pass
    
    def run_pipeline(self) -> pd.DataFrame:
        remote_df = self.load_from_remote()
        print("   -Letto file remoto")

        self.save_on_csv(remote_df)
        print("   -Salvato file remoto in locale")

        self.store_on_database(remote_df)

        db_df = self.load_from_database()
        print("   -Letti dati da una tabella su db")

        clean_df = self.clean_data(db_df)
        print("   -Pulizia dati completata e file pulito salvato")

        self.visualize(clean_df)
        print("   -Analisi e visualizzazione dati terminate")

        self.data = clean_df
        return clean_df
        

if __name__ == "__main__":
    config = DataSourceConfig()
    pipeline = DataPipeline(config)
    print("Pipeline avviata...")  
    final_df = pipeline.run_pipeline()
    print("Pipeline completata con successo!")
    print(final_df.head())
