import time

from probleme import greutate_totala, valoare_totala


def afiseaza_rucsac(nume, functie):
    start = time.time()
    solutie, scor, _ = functie()
    durata = time.time() - start
    print(nume)
    print("Solutie:", solutie)
    print("Valoare:", valoare_totala(solutie))
    print("Greutate:", greutate_totala(solutie))
    print("Fitness:", scor)
    print("Timp:", round(durata, 4), "secunde")
    print()


def afiseaza_de_jong(nume, functie):
    start = time.time()
    solutie, scor, _ = functie()
    durata = time.time() - start
    print(nume)
    print("Solutie:", [round(x, 4) for x in solutie])
    print("f(x):", round(scor, 6))
    print("Timp:", round(durata, 4), "secunde")
    print()
