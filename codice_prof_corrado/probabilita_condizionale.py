from fractions import Fraction
def probabilita_condizionale(p_a_inter_b, p_b):
    """
    Calcola la probabilità condizionata P(A|B) = P(A ∩ B) / P(B)

    Parametri:
        p_a_inter_b (float): probabilità dell'intersezione A ∩ B
        p_b (float): probabilità di B

    Ritorna:
        float: probabilità condizionata P(A|B)
    """
    if p_b == 0:
        raise ValueError("P(B) non può essere zero")
    return p_a_inter_b / p_b


# === Input utente ===
print("Calcolo della probabilità condizionata P(A|B)")
p_a_inter_b = float(Fraction("54/300"))
p_b = float(Fraction("130/300"))

# === Calcolo ===
p_a_dato_b = probabilita_condizionale(p_a_inter_b, p_b)

# === Output ===
print("\nRisultato:")
print(f"P(A|B) = {p_a_dato_b:.4f} → {p_a_dato_b:.2%}")
print(f"Interpretazione: sapendo che B è avvenuto, la probabilità che si verifichi anche A è {p_a_dato_b:.2%}")





from fractions import Fraction

def probabilita_condizionale(p_a_inter_b, p_b):
    """
    Calcola la probabilità condizionata P(A|B) = P(A ∩ B) / P(B)
    """
    if p_b == 0:
        raise ValueError("P(B) non può essere zero")
    return p_a_inter_b / p_b

# === Dati veicoli ===
veicoli = {
    "totale": 100,
    "Audi": {
        "totali": 25,
        "suv": 5
    },
    "Toyota": {
        "totali": 50,
        "suv": 25
    }
}

# === Calcolo probabilità con dizionario ===
p_a_inter_b = Fraction(veicoli["Audi"]["suv"], veicoli["totale"])     # P(SUV ∩ Audi)
p_b = Fraction(veicoli["Audi"]["totali"], veicoli["totale"])          # P(Audi)

# === Calcolo probabilità condizionata ===
p_a_dato_b = probabilita_condizionale(float(p_a_inter_b), float(p_b))

# === Output ===
print("Calcolo della probabilità condizionata P(SUV | Audi)")
print(f"P(SUV ∩ Audi) = {p_a_inter_b} = {float(p_a_inter_b):.4f}")
print(f"P(Audi) = {p_b} = {float(p_b):.4f}")
print(f"\nP(SUV | Audi) = {p_a_dato_b:.4f} → {p_a_dato_b:.2%}")
print(f"Interpretazione: sapendo che un veicolo è Audi, la probabilità che sia SUV è {p_a_dato_b:.2%}")
