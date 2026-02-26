"""from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from dati import X, y   # <--- IMPORTANTE

poly = PolynomialFeatures(degree=3) #Modello polinomiale → una curva più flessibile
X_poly = poly.fit_transform(X)

model = LinearRegression()
model.fit(X_poly, y)


poly = PolynomialFeatures(degree=3)
X_poly = poly.fit_transform(X)

model = LinearRegression()
model.fit(X_poly, y)
"""
