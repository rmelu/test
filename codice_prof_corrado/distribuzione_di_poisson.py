import math

lam = 3   # media (lambda)
k = 5     # numero di clienti

P = (lam**k) * math.exp(-lam) / math.factorial(k)

print(P)

#formula di poisson