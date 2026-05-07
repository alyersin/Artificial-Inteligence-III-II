import math
import random

from probleme import fitness_rucsac, solutie_rucsac_aleatoare, vecin_rucsac


def hill_climbing_rucsac(iteratii=2000):
    curenta = solutie_rucsac_aleatoare()
    cea_mai_buna = curenta[:]
    istoric = []

    for _ in range(iteratii):
        vecin = vecin_rucsac(curenta)
        if fitness_rucsac(vecin) > fitness_rucsac(curenta):
            curenta = vecin
        if fitness_rucsac(curenta) > fitness_rucsac(cea_mai_buna):
            cea_mai_buna = curenta[:]
        istoric.append(fitness_rucsac(cea_mai_buna))

    return cea_mai_buna, fitness_rucsac(cea_mai_buna), istoric


def simulated_annealing_rucsac(iteratii=3000, temperatura=100, racire=0.995):
    curenta = solutie_rucsac_aleatoare()
    cea_mai_buna = curenta[:]
    istoric = []

    for _ in range(iteratii):
        vecin = vecin_rucsac(curenta)
        diferenta = fitness_rucsac(vecin) - fitness_rucsac(curenta)
        if diferenta > 0 or random.random() < math.exp(diferenta / temperatura):
            curenta = vecin
        if fitness_rucsac(curenta) > fitness_rucsac(cea_mai_buna):
            cea_mai_buna = curenta[:]
        temperatura *= racire
        temperatura = max(temperatura, 0.001)
        istoric.append(fitness_rucsac(cea_mai_buna))

    return cea_mai_buna, fitness_rucsac(cea_mai_buna), istoric


def crossover(parinte1, parinte2):
    punct = random.randint(1, len(parinte1) - 1)
    return parinte1[:punct] + parinte2[punct:]


def mutatie_rucsac(solutie, probabilitate=0.05):
    copil = solutie[:]
    for i in range(len(copil)):
        if random.random() < probabilitate:
            copil[i] = 1 - copil[i]
    return copil


def algoritm_genetic_rucsac(generatii=250, marime_populatie=40):
    populatie = [solutie_rucsac_aleatoare() for _ in range(marime_populatie)]
    istoric = []

    for _ in range(generatii):
        populatie.sort(key=fitness_rucsac, reverse=True)
        parinti = populatie[:10]
        noua_populatie = parinti[:]

        while len(noua_populatie) < marime_populatie:
            p1 = random.choice(parinti)
            p2 = random.choice(parinti)
            copil = crossover(p1, p2)
            copil = mutatie_rucsac(copil)
            noua_populatie.append(copil)

        populatie = noua_populatie
        istoric.append(fitness_rucsac(max(populatie, key=fitness_rucsac)))

    cea_mai_buna = max(populatie, key=fitness_rucsac)
    return cea_mai_buna, fitness_rucsac(cea_mai_buna), istoric
