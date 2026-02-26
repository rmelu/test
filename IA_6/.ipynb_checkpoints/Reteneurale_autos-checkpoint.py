from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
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
