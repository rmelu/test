# %matplotlib inline questo serve per fare grafica nei notebook Jupyter

import numpy as np
import matplotlib.pyplot as plt
from collections import Counter  # ✅ Import corretto della classe Counter

# Spazio campionario del dado
s_dado = (1, 2, 3, 4, 5, 6)
print(f"Spazio campionario S = {s_dado}")
print(f"Cardinalità |S| = {len(s_dado)}")

# Simuliamo 100 lanci del dado
lanci = np.random.choice(s_dado, size=100)

# Contiamo le frequenze dei risultati
frequenze = Counter(lanci)

# Creiamo il grafico a barre
plt.bar(frequenze.keys(), frequenze.values(), color='lightgreen')
plt.xlabel('Valore del dado')
plt.ylabel('Frequenza')
plt.title('Distribuzione dei lanci del dado')
plt.grid(True)
plt.show()
