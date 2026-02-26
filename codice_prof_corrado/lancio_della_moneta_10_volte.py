import math

n = 10
k = 6
p = 0.5

# coefficiente binomiale C(n, k)
C = math.comb(n, k)

# probabilità binomiale
P = C * (p**k) * ((1-p)**(n-k))

print(P)