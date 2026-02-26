import matplotlib
matplotlib.use('TkAgg')
import numpy as np
import matplotlib.pyplot as plt


x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
z = [1, 3, 5, 7, 9]

plt.plot(x, y,  label="Linea Y")     # Crea un grafico a linee
plt.plot(x, z, label="Linea Z")      # Crea un altro grafico a linee
plt.legend()                        # Aggiunge la legenda
plt.title("Grafico Lineare")
plt.xlabel("Asse X")
plt.ylabel("Asse Y")
plt.grid(True)
plt.show()             # Mostra il grafico