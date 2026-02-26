import pandas as pd
import matplotlib.pyplot as plt
import os

class DataSourceConfig:
    # Cambia qui il file da usare: "cl" oppure "ds"
    csv_path: str = "/home/its/Esercizi_its/IA/test/codice_prof_stefano/lezione1/dati/rev/cl_company_intnl_revenues.csv"
    output_dir: str = "/home/its/Esercizi_its/IA/test/codice_prof_stefano/lezione1/visual/rev/"

class DataPipeline:
    def __init__(self, config: DataSourceConfig):
        self.config = config
        self.years = list(map(str, range(1995, 2025)))
        self.first_decade = list(map(str, range(1995, 2005)))
        self.second_decade = list(map(str, range(2005, 2015)))
        self.third_decade = list(map(str, range(2015, 2025)))
        self.data = None

    def ensure_output_dir(self):
        os.makedirs(self.config.output_dir, exist_ok=True)

    def load_from_csv(self) -> pd.DataFrame:
        return pd.read_csv(self.config.csv_path)

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        df['Total'] = df[self.years].sum(axis=1)
        return df
    
    def visualize_line(self, df: pd.DataFrame):
        rev_tot = df.loc[:, self.years].sum(axis=0)
        rev_tot.plot(kind="line", figsize=(10,6))
        plt.title("Fatturato totale (1995-2024)")
        plt.ylabel("Valori")
        plt.xlabel("Anni")
        plt.savefig(os.path.join(self.config.output_dir, "plot_line.png"))
        plt.show()
        plt.close()

    def visualize_bar(self, df: pd.DataFrame):
        df.index = df['Country']
        df.loc['China', self.years].plot(kind="bar", color="blue", alpha=0.7)
        df.loc['Brazil', self.years].plot(kind="bar", color="red", alpha=0.5)
        plt.title("Fatturato Brasile vs Cina (1995-2024)")
        plt.savefig(os.path.join(self.config.output_dir, "plot_bar.png"))
        plt.show()
        plt.close()

    def visualize_pie(self, df: pd.DataFrame):
        df_region_95 = df.groupby("Region").agg({"1995":"sum"})
        df_region_24 = df.groupby("Region").agg({"2024":"sum"})
        fig, axes = plt.subplots(1,2, figsize=(14,7))
        df_region_95["1995"].plot(kind="pie", autopct="%1.1f%%", ax=axes[0], startangle=90)
        axes[0].set_title("Percentuale per regione (1995)")
        df_region_24["2024"].plot(kind="pie", autopct="%1.1f%%", ax=axes[1], startangle=90)
        axes[1].set_title("Percentuale per regione (2024)")
        plt.savefig(os.path.join(self.config.output_dir, "plot_pie.png"))
        plt.show()
        plt.close()

    def visualize_all(self, df: pd.DataFrame):
        fig, axes = plt.subplots(2,2, figsize=(14,10))

    # Line plot totale
        rev_tot = df.loc[:, self.years].sum(axis=0)
        rev_tot.plot(kind="line", ax=axes[0,0])
        axes[0,0].set_title("Totale (1995-2024)")

        # Bar chart Cina vs Brasile
        df.index = df['Country']
        df.loc['China', self.years].plot(kind="bar", color="blue", alpha=0.7, ax=axes[0,1])
        df.loc['Brazil', self.years].plot(kind="bar", color="red", alpha=0.5, ax=axes[0,1])
        axes[0,1].set_title("Cina vs Brasile")

        # Pie 1995
        df_region_95 = df.groupby("Region").agg({"1995":"sum"})
        df_region_95["1995"].plot(kind="pie", autopct="%1.1f%%", startangle=90, ax=axes[1,0])
        axes[1,0].set_title("Quote per regione (1995)")

        # Pie 2024
        df_region_24 = df.groupby("Region").agg({"2024":"sum"})
        df_region_24["2024"].plot(kind="pie", autopct="%1.1f%%", startangle=90, ax=axes[1,1])
        axes[1,1].set_title("Quote per regione (2024)")

        plt.tight_layout()
        plt.savefig(os.path.join(self.config.output_dir, "plots_grouped.png"))
        plt.show()
        plt.close()

    def run_pipeline(self):
        self.ensure_output_dir()
        df = self.load_from_csv()
        print("   -Letto file locale")
        df = self.clean_data(df)
        self.visualize_line(df)
        self.visualize_bar(df)
        self.visualize_pie(df)
        print("   -Pipeline completata")
        self.data = df
        return df

if __name__ == "__main__":
    config = DataSourceConfig()
    pipeline = DataPipeline(config)
    print("Pipeline avviata...")
    final_df = pipeline.run_pipeline()
    print(final_df.head())

