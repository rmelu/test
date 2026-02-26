import pandas as pd
import matplotlib.pyplot as plt
#import seaborn as sns



ROSSO = "\033[91m"
VERDE = "\033[92m"
GIALLO = "\033[93m"
BLU = "\033[94m"
MAGENTA = "\033[95m"
RESET = "\033[0m"
CAINO = "\033[36m"
BIANCO = "\033[37m"
BRIGHT_CYAN = "\033[96m"



class DataPipeline:
    def __init__(self):
        self.csv_path = "../dati/raw_data.csv"
        self.clean_csv_path = "../dati/clean_data.csv"
        self.output_plot = "../visual/scatter_plot.png"


    def caricamento_dati(self) -> pd.DataFrame:
        """Carica i dati da un file CSV in un DataFrame pandas."""
        df = pd.read_csv(self.csv_path)
        return df
    

    def salvataggio_dati(self, df: pd.DataFrame) -> None:
        """Salva il DataFrame pandas in un file CSV."""
        df.to_csv(self.clean_csv_path)
    

    def preprocessamento_dati(self, df: pd.DataFrame) -> None:
        """Esegue il preprocessamento dei dati."""
        #pulizia e preparazione dati
        df["is_healthy"] = (df["screen_time_hours"] < 4) & (df["sleep_hours"] >= 8)
        self.salvataggio_dati(df)
        return df


    def visualizzazione_dati(self, df: pd.DataFrame) -> None:
       #visualizzazione dati
        plt.figure(figsize=(10,6))
        true_data = df[df["is_healthy"] == True]
        false_data = df[df["is_healthy"] == False]
        plt.scatter(true_data["screen_time_hours"], true_data['math_score'], color='cyan', label='Vero', alpha=0.6, s=100)
        plt.scatter(false_data["screen_time_hours"], false_data['math_score'], color='magenta', label='Falso', alpha=0.6, s=100)   
       # print(type(true_data))
       # print(true_data)
       # plt.scatter(true_data["screen_time_hours"], true_data['math_score'], color='green', label='True')
       # plt.scatter(false_data["screen_time_hours"], false_data['math_score'], color='red', label='False')
        plt.xlabel('Screen Time Hours')
        plt.ylabel('Math Score')
        plt.title('Screen Time hours vs Math Score')
        plt.legend()
        plt.savefig(self.output_plot)
        plt.close()


         #visualizzazione dati
        #plt.figure(figsize=(10,6))
        #plt.title('Screen Time hours vs Math Score')
        #sns.scatterplot(data=df, x='screen_time_hours', y='math_score', hue='is_healthy')    
        #plt.savefig(self.output_plot)
        #plt.close()

    def esegui_pipeline(self) -> pd.DataFrame:
        """Esegue l'intera pipeline di dati."""
        raw_df = self.caricamento_dati()
        print(" Letti dati da un file csv")
        clean_df = self.preprocessamento_dati(raw_df)
        print(" Pulizia dati completata")
        self.visualizzazione_dati(clean_df)
        print(f"{GIALLO} Visualizzazione dati completata")
        #print(clean_df.columns)



if __name__ == "__main__":
    pipeline = DataPipeline()
    print(f"{MAGENTA} pipeline avviata!!")
    pipeline.esegui_pipeline()
    print(f"{CAINO}Pipeline completata :) 🎉 ")
    

   # def pulizia_dati(self, df: pd.dataFrame) -> pd.dataframe:
        #Pulisce i dati rimuovendo valori nulli e duplicati.
    #    df = df.dropna()
     #   df = df.drop_duplicates()
      #  return df


















import pandas as pd
import matplotlib.pyplot as plt

ROSSO = "\033[91m"
VERDE = "\033[92m"
GIALLO = "\033[93m"
BLU = "\033[94m"
MAGENTA = "\033[95m"
RESET = "\033[0m"
CAINO = "\033[36m"
BIANCO = "\033[37m"
BRIGHT_CYAN = "\033[96m"

class DataPipeline:
    def __init__(self):
        self.csv_path = "../dati/raw_data.csv"
        self.clean_csv_path = "../dati/clean_data.csv"
        self.output_plot = "../visual/scatter_plot.png"

    def caricamento_dati(self) -> pd.DataFrame:
        print(f"{BLU}Caricamento dati da: {self.csv_path}")
        df = pd.read_csv(self.csv_path)
        print(f"{VERDE}Dati caricati: {df.shape}")
        return df

    def salvataggio_dati(self, df: pd.DataFrame) -> None:
        df.to_csv(self.clean_csv_path, index=False)

    def preprocessamento_dati(self, df: pd.DataFrame) -> pd.DataFrame:
        required_columns = {"screen_time_hours", "sleep_hours", "math_score"}
        if not required_columns.issubset(df.columns):
            raise ValueError(f"{ROSSO}Colonne mancanti nel CSV: {required_columns - set(df.columns)}{RESET}")
        df["is_healthy"] = (df["screen_time_hours"] < 4) & (df["sleep_hours"] >= 8)
        self.salvataggio_dati(df)
        return df

    def visualizzazione_dati(self, df: pd.DataFrame) -> None:
        plt.figure(figsize=(10, 6))
        true_data = df[df["is_healthy"] == True]
        false_data = df[df["is_healthy"] == False]
        plt.scatter(true_data["screen_time_hours"], true_data["math_score"], color='cyan', label='Vero', alpha=0.6, s=100)
        plt.scatter(false_data["screen_time_hours"], false_data["math_score"], color='magenta', label='Falso', alpha=0.6, s=100)
        plt.xlabel('Screen Time Hours')
        plt.ylabel('Math Score')
        plt.title('Screen Time hours vs Math Score')
        plt.legend()
        plt.savefig(self.output_plot)
        plt.close()

    def esegui_pipeline(self) -> pd.DataFrame:
        raw_df = self.caricamento_dati()
        print(" Letti dati da un file csv")
        clean_df = self.preprocessamento_dati(raw_df)
        print(" Pulizia dati completata")
        self.visualizzazione_dati(clean_df)
        print(f"{GIALLO} Visualizzazione dati completata")

if __name__ == "__main__":
    pipeline = DataPipeline()
    print(f"{MAGENTA} pipeline avviata!!")
    pipeline.esegui_pipeline()
    print(f"{CAINO}Pipeline completata :) 🎉 ")
