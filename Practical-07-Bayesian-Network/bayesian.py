
from itertools import product

def calculate(evidence):
    total = 0
    rain_true = 0

    for c, r, s in product([0, 1], repeat=3):
        p = (0.5 if c else 0.5)

        p *= (0.8 if r else 0.2) if c else (0.2 if r else 0.8)
        p *= (0.1 if s else 0.9) if c else (0.5 if s else 0.5)

        wet_prob = {
            (1, 1): 0.99,
            (1, 0): 0.90,
            (0, 1): 0.90,
            (0, 0): 0.01
        }[(r, s)]

        p *= wet_prob if evidence == "yes" else (1 - wet_prob)

        total += p

        if r == 1:
            rain_true += p

    return round((rain_true / total) * 100, 2)
