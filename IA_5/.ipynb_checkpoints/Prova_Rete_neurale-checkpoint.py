from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# 1. Carico un dataset già incluso (Iris)
data = load_iris()
X = data.data
y = data.target

# 2. Divido in train e test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Modello
model = Sequential([
    Dense(16, activation='relu', input_shape=(X_train.shape[1],)),
    Dense(8, activation='relu'),
    Dense(3, activation='softmax')
])

model.compile(
    optimizer='adam',# Ottimizzatore
    loss='sparse_categorical_crossentropy', # Per classificazione multi-classe
    metrics=['accuracy'] # Metriche di valutazione
)

# 4. Addestramento
model.fit(X_train, y_train, epochs=50, batch_size=16)

# 5. Valutazione
loss, accuracy = model.evaluate(X_test, y_test)
print(f'Test Loss: {loss:.4f}, Test Accuracy: {accuracy:.4f}')
