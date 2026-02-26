import numpy as np
from sklearn.linear_model import LinearRegression

# Dati reali (metri quadri)
X = np.array([[40],[50],[70],[90],[120],[150]])

# Prezzi in migliaia di euro
y = np.array([500, 650, 700, 850, 900, 1100])

model = LinearRegression()
model.fit(X, y)

print("Coefficiente:", model.coef_)
print("Intercetta:", model.intercept_)
print("Prezzo previsto per affitto 150 mq:", model.predict([[150]]))





