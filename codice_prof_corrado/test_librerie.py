import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Dati di esempio
df = pd.DataFrame({
    'x': np.arange(10),
    'y': np.arange(10) + np.random.randn(10)
})

# Grafico con Seaborn
sns.scatterplot(data=df, x='x', y='y')
plt.savefig('../visual/seaborn_scatter.png')
print("Grafico Seaborn salvato in ../visual")

# Regressione con Scikit-learn
model = LinearRegression()
model.fit(df[['x']], df['y'])
print("Coefficiente:", model.coef_[0])
print("Intercetta:", model.intercept_)

# Connessione simulata con psycopg
try:
    import psycopg
    print("psycopg è installato correttamente!")
except ImportError:
    print("psycopg non è installato.")
