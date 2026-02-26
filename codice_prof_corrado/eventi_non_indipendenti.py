# Probabilità degli eventi
P_A = 26/52          # carta rossa
P_B = 12/52          # carta figura

# Probabilità congiunta: carta rossa e figura
P_A_intersect_B = 6/52

print("P(A) =", P_A)
print("P(B) =", P_B)
print("P(A ∩ B) =", P_A_intersect_B)

# Verifica indipendenza
indipendenti = (P_A * P_B) == P_A_intersect_B
print("A e B sono indipendenti?", indipendenti)

"""Due eventi sono indipendenti quando vale questa condizione:
P(A∩B)=P(A)⋅P(B)
  
  ✅ Conclusione

A e B sono indipendenti perché la probabilità che accadano insieme è
 esattamente uguale al prodotto delle loro probabilità singole.

In altre parole:

    Sapere che la carta è rossa non cambia la probabilità che sia una figura.

    Sapere che è una figura non cambia la probabilità che sia rossa.

"""