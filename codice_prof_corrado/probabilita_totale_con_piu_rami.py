# Probabilità dei canali
P_web = 0.50
P_tel = 0.30
P_ref = 0.20

# Tassi di conversione
P_conv_web = 0.04
P_conv_tel = 0.06
P_conv_ref = 0.10

# 1. Probabilità totale di conversione
P_conv = (P_conv_web * P_web +
          P_conv_tel * P_tel +
          P_conv_ref * P_ref)

# 2. Probabilità che un cliente provenga da Referral (Bayes)
P_ref_given_conv = (P_conv_ref * P_ref) / P_conv

print("Probabilità totale di conversione:", P_conv)
print("Probabilità che il cliente provenga da Referral:", P_ref_given_conv)

