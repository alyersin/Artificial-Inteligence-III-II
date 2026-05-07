import math
import random

from probleme import (
    LIMITA_DREAPTA,
    LIMITA_STANGA,
    functie_de_jong,
    solutie_de_jong_aleatoare,
    vecin_de_jong,
)


def hill_climbing_de_jong(iteratii=3000):
    curenta = solutie_de_jong_aleatoare()
    cea_mai_buna = curenta[:]
    istoric = []

    for _ in range(iteratii):
        vecin = vecin_de_jong(curenta)
        if functie_de_jong(vecin) < functie_de_jong(curenta):
            curenta = vecin
        if functie_de_jong(curenta) < functie_de_jong(cea_mai_buna):
            cea_mai_buna = curenta[:]
        istoric.append(functie_de_jong(cea_mai_buna))

    return cea_mai_buna, functie_de_jong(cea_mai_buna), istoric


def simulated_annealing_de_jong(iteratii=4000, temperatura=10, racire=0.997):
    curenta = solutie_de_jong_aleatoare()
    cea_mai_buna = curenta[:]
    istoric = []

    for _ in range(iteratii):
        vecin = vecin_de_jong(curenta)
        diferenta = functie_de_jong(vecin) - functie_de_jong(curenta)
        if diferenta < 0 or random.random() < math.exp(-diferenta / temperatura):
            curenta = vecin
        if functie_de_jong(curenta) < functie_de_jong(cea_mai_buna):
            cea_mai_buna = curenta[:]
        temperatura *= racire
        temperatura = max(temperatura, 0.001)
        istoric.append(functie_de_jong(cea_mai_buna))

    return cea_mai_buna, functie_de_jong(cea_mai_buna), istoric


def crossover_real(parinte1, parinte2):
    return [(a + b) / 2 for a, b in zip(parinte1, parinte2)]


def mutatie_de_jong(solutie, probabilitate=0.15, pas=0.4):
    copil = solutie[:]
    for i in range(len(copil)):
        if random.random() < probabilitate:
            copil[i] += random.uniform(-pas, pas)
            copil[i] = max(LIMITA_STANGA, min(LIMITA_DREAPTA, copil[i]))
    return copil


def algoritm_genetic_de_jong(generatii=300, marime_populatie=50):
    populatie = [solutie_de_jong_aleatoare() for _ in range(marime_populatie)]
    istoric = []

    for _ in range(generatii):
        populatie.sort(key=functie_de_jong)
        parinti = populatie[:12]
        noua_populatie = parinti[:]

        while len(noua_populatie) < marime_populatie:
            p1 = random.choice(parinti)
            p2 = random.choice(parinti)
            copil = crossover_real(p1, p2)
            copil = mutatie_de_jong(copil)
            noua_populatie.append(copil)

        populatie = noua_populatie
        istoric.append(functie_de_jong(min(populatie, key=functie_de_jong)))

    cea_mai_buna = min(populatie, key=functie_de_jong)
    return cea_mai_buna, functie_de_jong(cea_mai_buna), istoric
