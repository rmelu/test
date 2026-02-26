from sklearn.linear_model import LogisticRegression
import numpy as np

# X = numero di parole sospette (esempio)
X = np.array([[1],[2],[3],[5],[7],[10]])

# y = 0 = non spam, 1 = spam
y = np.array([0, 0, 0, 1, 1, 1])

model = LogisticRegression()
model.fit(X, y)

print("Email con 4 parole sospette:", model.predict([[4]]))
