# %matplotlib inline questo serve per fare grafica nei notebook Jupyter

import numpy as np
import matplotlib.pyplot as plt
from collections import Counter  # ✅ Import corretto della classe Counter

# Spazio campionario del dado
semi = ['cuori', 'quadri', 'fiori', 'picche']
valori = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K']
#creamo il mazzo di carte
mazzo = [(valore, seme) for seme in semi for valore in valori]
print(f"Mazzo di carte = len {len(mazzo)} carte\n")

carta_re = [c for c in mazzo if c[0] == 'K']
carte_cuori = [c for c in mazzo if c[1] == 'cuori']
carte_re_cuori = [c for c in mazzo if c[0] == 'K' and c[1] == 'cuori']

p_re = len(carta_re) / len(mazzo)
p_cuori = len(carte_cuori) / len(mazzo)
p_re_e_cuori = len(carte_re_cuori) / len(mazzo)
p_re_dato_cuori = p_re_e_cuori / p_cuori
print("Probabilità")
print(f"P(Re) = {p_re:.4f}")
print(f"P(Cuori) = {p_cuori:.4f}")
print(f"P(Re ∩ Cuori) = {p_re_e_cuori:.4f} → {p_re_e_cuori:.2%}")
print(f"P(Re | Cuori) = {p_re_dato_cuori:.4f} → {p_re_dato_cuori:.2%}\n")