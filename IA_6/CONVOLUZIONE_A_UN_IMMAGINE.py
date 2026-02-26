import cv2
import matplotlib.pyplot as plt
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, UpSampling2D


# 1. Carica l'immagine (rispetta maiuscole/minuscole!)
img = cv2.imread("Tigre.jpg", cv2.IMREAD_GRAYSCALE)

# Controllo: se img è None, il file non è stato trovato
if img is None:
    print("Errore: immagine non trovata. Controlla il nome del file.")
    exit()

 # 2. Ridimensiona per la CNN e normalizza i pixel
img = cv2.resize(img, (128,128)) 
img = img.astype("float32") / 255.0 


# 3. Aggiungi dimensioni per la CNN e reshape per il batch
#il batch è un insieme di immagini che vengono processate insieme durante l'addestramento.  
img_input = img.reshape(1,128,128,1)


# 4. Costruisco un autoencoder (impara a ricostruire l’immagine)   
model = Sequential([ 
    Conv2D(8, (3,3), activation='relu', padding='same', input_shape=(128,128,1)), 
    MaxPooling2D((2,2), padding='same'), 
    Conv2D(16, (3,3), activation='relu', padding='same'), 
    MaxPooling2D((2,2), padding='same'), 
    
    Conv2D(16, (3,3), activation='relu', padding='same'), 
    UpSampling2D((2,2)), 
    Conv2D(8, (3,3), activation='relu', padding='same'), 
    UpSampling2D((2,2)), 
    Conv2D(1, (3,3), activation='sigmoid', padding='same') 

]) 

model.compile(optimizer='adam', loss='mse')

# 5. Addestramento (impara a ricostruire l’immagine)
model.fit(img_input, img_input, epochs=50) 
 
# 6. Ricostruzione
reconstructed = model.predict(img_input)[0].reshape(128,128) 


# 7. Visualizzazione

plt.figure(figsize=(12,6)) 
plt.subplot(1,2,1) 
plt.title("Originale") 
plt.imshow(img, cmap='gray') 
plt.axis('off') 

plt.subplot(1,2,2) 
plt.title("Ricostruita (imparata)") 
plt.imshow(reconstructed, cmap='gray') 
plt.axis('off') 

# 8. Salvataggio dell'immagine ricostruita (ricorda di scalare i pixel da [0,1] a [0,255])  
cv2.imwrite("ricostruita.png", (reconstructed*255).astype("uint8")) #facciamo astype uint8 per convertire i pixel in interi da 0 a 255, che è il formato standard per le immagini.  



import os
print("sto salvando in: os.getcwd()")