from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt
import pandas as pd

# Carica dati
data = pd.read_csv("../codice_prof_stefano/lezione1/dati/autos/auto_clean.csv")

# 1. Converti categoriche in dummy cosa fa dummy? Crea nuove colonne per ogni categoria e assegna 1 o 0 a seconda della presenza della categoria in quella riga. drop_first=True evita la multicollinearità eliminando una colonna dummy.
data = pd.get_dummies(data, drop_first=True)

# 2. Rimuovi eventuali NaN
data = data.dropna()

# 3. Usa tutte le colonne tranne l'ultima come X
X = data.iloc[:, :-1]

# 4. Usa l'ultima colonna come y
y = data.iloc[:, -1]

#facciamo la normalizzazione dei dati, cosa fa MinMaxScaler? Trasforma i dati in un intervallo compreso tra 0 e 1, rendendo più facile per il modello apprendere.
scaler = MinMaxScaler()
X = scaler.fit_transform(X)

# 5. Train-test split cosa fa train_test_split? Divide i dati in un set di addestramento e un set di test.
#  test_size=0.2 significa che il 20% dei dati sarà usato per il test, mentre il restante 80% sarà usato per l'addestramento. 
# random_state=42 garantisce che la divisione sia riproducibile.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 6. Modello cosa fa Sequential? Sequential è un modello lineare in cui i layer sono impilati uno dopo l'altro. 
# Dense è un layer completamente connesso, dove ogni neurone è connesso a tutti i neuroni del layer precedente. 
# activation='relu' specifica la funzione di attivazione ReLU, che introduce non linearità nel modello. 
# input_shape=(X_train.shape[1],) indica la forma dell'input, che corrisponde al numero di caratteristiche nei dati di addestramento.     
model = Sequential()
model.add(Dense(64, activation='relu', input_shape=(X_train.shape[1],)))
model.add(Dense(32, activation='relu'))
model.add(Dense(1))

model.compile(optimizer='adam', loss='mean_squared_error') #cosa fa compile? Configura il modello per l'addestramento specificando l'ottimizzatore e la funzione di perdita.

# 7. Training
history = model.fit(X_train, y_train, epochs=100, validation_split=0.2)

# 8. Grafico
plt.plot(history.history['loss'], label='train loss')
plt.plot(history.history['val_loss'], label='validation loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.savefig('loss_plot.png')  # Salva il grafico come immagine

# 9. Test
test_loss = model.evaluate(X_test, y_test)
print(f'Test Loss: {test_loss}')

"""

🔥 EPOCH 1
Codice

loss: 1457702.25
val_loss: 317100.65

👉 La rete parte con pesi casuali → predizioni completamente sbagliate
👉 La loss è enorme (1.4 milioni)
👉 La val_loss è più bassa perché il validation set ha valori diversi

È normalissimo. L’epoch 1 è sempre un disastro.
🔥 EPOCH 2
Codice

loss: 123559.64
val_loss: 44704.80

👉 La rete ha imparato qualcosa
👉 L’errore crolla da 1.4M → 123k
👉 La val_loss scende da 317k → 44k

La rete sta imparando velocemente.
🔥 EPOCH 3–5
Codice

loss: 129620 → 247951 → 139842
val_loss: 271918 → 216621 → 56096

👉 La loss oscilla: è normale
👉 La rete sta ancora cercando la direzione giusta
👉 La val_loss scende molto → buon segno

Fase di assestamento.
🔥 EPOCH 6
Codice

loss: 24611
val_loss: 5520

👉 BOOM: la rete ha trovato una direzione ottima
👉 L’errore crolla di nuovo
👉 La val_loss è molto bassa

La rete ha imparato una struttura importante del dataset.
🔥 EPOCH 7–12
Codice

loss: 23508 → 45314 → 27970 → 4563 → 5573 → 9995
val_loss: 33504 → 30710 → 6255 → 3000 → 13982 → 11168

👉 Oscillazioni normali
👉 La loss scende in media
👉 La rete sta ancora regolando i pesi

La rete sta convergendo.
🔥 EPOCH 13–20
Codice

loss: 5256 → 1154 → 2821 → 2892 → 1226 → 1325 → 1590 → 1115
val_loss: 2979 → 1672 → 2541 → 1740 → 2270 → 3321 → 2809 → 1722

👉 La loss scende molto
👉 La val_loss oscilla ma rimane nella stessa zona
👉 La rete sta imparando pattern più fini

Fase di fine-tuning.
🔥 EPOCH 21–40

Qui la loss scende lentamente:
Codice

971 → 1090 → 963 → 860 → 892 → 869 → 844 → 832 → 853 → 808 → 799 → 795 → 787 → 783 → 768 → 767 → 750 → 770 → 735 → 746

👉 La rete sta stabilizzando i pesi
👉 La val_loss oscilla molto (dataset piccolo)
👉 Nessun overfitting grave

La rete sta imparando in modo stabile.
🔥 EPOCH 41–100

La loss continua a scendere lentamente:
Codice

730 → 709 → 676 → 669 → 661 → 638 → 623 → 624 → 640 → 624 → 610 → 601 → 593 → 598 → 586 → 595 → 584 → 582 → 583 → 569 → 569 → 563 → 555 → 553 → 556 → 544 → 566 → 557 → 555 → 536 → 525 → 527 → 519 → 515 → 523 → 507 → 513 → 503 → 497 → 505 → 497 → 488 → 513 → 516 → 477 → 483 → 472 → 480 → 468 → 453 → 448 → 456 → 446 → 448 → 431 → 438 → 428 → 419 → 423 → 442

👉 La loss scende lentamente ma costantemente
👉 La val_loss oscilla ma rimane nella stessa fascia
👉 La rete non peggiora → non c’è overfitting serio

La rete ha imparato tutto quello che può dal dataset.
🔥 TEST LOSS
Codice

Test Loss: 2224.92

👉 Il test set è più difficile
👉 Contiene combinazioni di dummy mai viste
👉 È normale che la test loss sia più alta della val_loss

Il modello generalizza abbastanza bene.
🧠 COSA SIGNIFICA TUTTO QUESTO?

    La rete parte male → normalissimo

    Impara velocemente → ottimo

    Oscilla → normale con dataset piccolo

    Converge lentamente → perfetto

    Non overfitte troppo → bene

    Test loss accettabile → il modello funziona

👉 Il tuo modello sta imparando correttamente.
"""    


