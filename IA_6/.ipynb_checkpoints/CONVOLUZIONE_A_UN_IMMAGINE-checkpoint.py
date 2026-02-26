import cv2
import matplotlib.pyplot as plt
import numpy as np

# 1. Carica l'immagine (rispetta maiuscole/minuscole!)
img = cv2.imread("Tigre.jpg", cv2.IMREAD_GRAYSCALE)

# Controllo: se img è None, il file non è stato trovato
if img is None:
    print("Errore: immagine non trovata. Controlla il nome del file.")
    exit()

# 2. Mostra immagine originale
plt.figure(figsize=(6,6))
plt.title("Immagine originale")
plt.imshow(img, cmap='gray')
plt.axis('off')
plt.show()

# 3. Definisci un filtro (kernel) per i bordi
kernel = np.array([
    [-1, -1, -1],
    [-1,  8, -1],
    [-1, -1, -1]
])

# 4. Applica la convoluzione
filtered = cv2.filter2D(img, -1, kernel)

# 5. Mostra immagine filtrata
plt.figure(figsize=(6,6))
plt.title("Dopo convoluzione (Edge Detection)")
plt.imshow(filtered, cmap='gray')
plt.axis('off')
plt.show()
