import random

CAPACITATE = 165
GREUTATI = [23, 31, 29, 44, 53, 38, 63, 85, 89, 82]
VALORI = [92, 57, 49, 68, 60, 43, 67, 84, 87, 72]

DIMENSIUNE_DE_JONG = 5
LIMITA_STANGA = -5.12
LIMITA_DREAPTA = 5.12


def greutate_totala(solutie):
    return sum(g * x for g, x in zip(GREUTATI, solutie))


def valoare_totala(solutie):
    return sum(v * x for v, x in zip(VALORI, solutie))


def fitness_rucsac(solutie):
    greutate = greutate_totala(solutie)
    valoare = valoare_totala(solutie)
    if greutate <= CAPACITATE:
        return valoare
    return valoare - 10 * (greutate - CAPACITATE)


def solutie_rucsac_aleatoare():
    return [random.randint(0, 1) for _ in GREUTATI]


def vecin_rucsac(solutie):
    vecin = solutie[:]
    pozitie = random.randrange(len(vecin))
    vecin[pozitie] = 1 - vecin[pozitie]
    return vecin


def functie_de_jong(solutie):
    return sum(x * x for x in solutie)


def solutie_de_jong_aleatoare():
    return [random.uniform(LIMITA_STANGA, LIMITA_DREAPTA) for _ in range(DIMENSIUNE_DE_JONG)]


def vecin_de_jong(solutie, pas=0.2):
    vecin = solutie[:]
    pozitie = random.randrange(len(vecin))
    vecin[pozitie] += random.uniform(-pas, pas)
    vecin[pozitie] = max(LIMITA_STANGA, min(LIMITA_DREAPTA, vecin[pozitie]))
    return vecin
