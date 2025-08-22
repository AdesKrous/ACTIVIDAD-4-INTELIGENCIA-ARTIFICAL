from itertools import product

# Definimos las combinaciones posibles para P, R, Q (verdadero o falso)
variables = ['P', 'R', 'Q']
combinaciones = list(product([False, True], repeat=3))

# Función para evaluar fórmulas
def evaluar_formula(formula, P, R, Q):
    if formula == "P ∧ ¬R":
        return P and not R
    elif formula == "R → ¬Q":
        return (not R) or (not Q)
    elif formula == "(P ∧ R ∧ ¬Q) ∨ (P ∧ ¬R ∧ Q) ∨ (¬P ∧ R ∧ Q)":
        return (P and R and not Q) or (P and not R and Q) or (not P and R and Q)
    elif formula == "[(P ∧ R ∧ ¬Q) ∨ (P ∧ ¬R ∧ Q) ∨ (¬P ∧ R ∧ Q)] ∨ (P ∧ R ∧ Q)":
        return (P and R and not Q) or (P and not R and Q) or (not P and R and Q) or (P and R and Q)
    elif formula == "¬(P ∧ R ∧ Q)":
        return not (P and R and Q)
    elif formula == "(P ∨ R ∨ Q) ∧ ¬(P ∧ R ∧ Q)":
        return (P or R or Q) and not (P and R and Q)
    elif formula == "R → [(P ∧ ¬Q) ∨ (¬P ∧ Q)]":
        return (not R) or ((P and not Q) or (not P and Q))
    elif formula == "Q ↔ R":
        return Q == R
    return False

# Predicados a evaluar
predicados = [
    "Paco es culpable y Ramón inocente: P ∧ ¬R",
    "Quique es inocente si no lo es Ramón: R → ¬Q",
    "Exactamente dos de los hermanos son culpables: (P ∧ R ∧ ¬Q) ∨ (P ∧ ¬R ∧ Q) ∨ (¬P ∧ R ∧ Q)",
    "Al menos dos de los hermanos son culpables: [(P ∧ R ∧ ¬Q) ∨ (P ∧ ¬R ∧ Q) ∨ (¬P ∧ R ∧ Q)] ∨ (P ∧ R ∧ Q)",
    "Como mucho hay dos hermanos que sean culpables: ¬(P ∧ R ∧ Q)",
    "Alguno de los tres hermanos es culpable pero no los tres a la vez: (P ∨ R ∨ Q) ∧ ¬(P ∧ R ∧ Q)",
    "Si Ramón fuera culpable tendría exactamente un cómplice: R → [(P ∧ ¬Q) ∨ (¬P ∧ Q)]",
    "Quique y Ramón son ambos inocentes o ambos culpables: Q ↔ R"
]

# Imprimir tablas de verdad
for formula in predicados:
    print(f"\nTabla de verdad para: {formula}")
    print("| P | R | Q | Resultado |")
    print("|---|---|---|-----------|")
    for P, R, Q in combinaciones:
        resultado = evaluar_formula(formula.split(": ")[1], P, R, Q)
        print(f"| {int(P)} | {int(R)} | {int(Q)} | {int(resultado)} |")