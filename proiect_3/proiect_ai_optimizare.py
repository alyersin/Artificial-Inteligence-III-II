import random

from afisare import afiseaza_de_jong, afiseaza_rucsac
from algoritmi_de_jong import (
    algoritm_genetic_de_jong,
    hill_climbing_de_jong,
    simulated_annealing_de_jong,
)
from algoritmi_rucsac import (
    algoritm_genetic_rucsac,
    hill_climbing_rucsac,
    simulated_annealing_rucsac,
)
from probleme import CAPACITATE


def main():
    random.seed(7)

    print("Problema 0-1 Knapsack")
    print("Capacitate:", CAPACITATE)
    print()
    afiseaza_rucsac("Hill Climbing", hill_climbing_rucsac)
    afiseaza_rucsac("Simulated Annealing", simulated_annealing_rucsac)
    afiseaza_rucsac("Algoritm Genetic", algoritm_genetic_rucsac)

    print("Problema continua De Jong 1")
    print()
    afiseaza_de_jong("Hill Climbing", hill_climbing_de_jong)
    afiseaza_de_jong("Simulated Annealing", simulated_annealing_de_jong)
    afiseaza_de_jong("Algoritm Genetic", algoritm_genetic_de_jong)


if __name__ == "__main__":
    main()
