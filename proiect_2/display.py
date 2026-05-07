# Afiseaza labirintul simplu sau cu drumul solutiei marcat cu o.
def afiseaza_labirint(labirint, drum=None):
    stari_drum = {pas["stare"] for pas in drum} if drum else set()

    for r in range(labirint["rows"]):
        simboluri = []
        for c in range(labirint["cols"]):
            pozitie = (r, c)
            if pozitie == labirint["start"]:
                simboluri.append("S")
            elif pozitie == labirint["goal"]:
                simboluri.append("G")
            elif pozitie in stari_drum:
                simboluri.append("o")
            elif labirint["grid"][r][c] == 1:
                simboluri.append("#")
            else:
                simboluri.append(".")
        print(" ".join(simboluri))
    print()


# Cerinta 9: aici se afiseaza solutia ca succesiune de stari si tranzitiile dintre ele.
def afiseaza_drum(drum):
    if not drum:
        return

    for pas in drum:
        if pas["pas"] == 0:
            print(f"Pas 0: START {pas['stare']}")
        else:
            stare_anterioara = drum[pas["pas"] - 1]["stare"]
            print(
                f"Pas {pas['pas']}: {stare_anterioara} --[{pas['actiune']}]--> {pas['stare']}"
            )


# Cerinta 9: aici se afiseaza statisticile cerute la fiecare rulare
# (adancime, cost, noduri explorate, timp de executie, plus drumul complet daca exista).
def afiseaza_rezultat(labirint, rezultat):
    print("=" * 60)
    print("Algoritm:", rezultat["algoritm"])
    print("Solutie gasita:", "DA" if rezultat["solutie_gasita"] else "NU")
    print("Motiv oprire:", rezultat["motiv_oprire"])
    print("Adancime solutie:", rezultat["adancime_solutie"] if rezultat["solutie_gasita"] else "-")
    print("Cost total:", rezultat["cost_total"] if rezultat["solutie_gasita"] else "-")
    print("Noduri explorate:", rezultat["noduri_explorate"])
    print("Noduri generate:", rezultat["noduri_generate"])
    print("Frontiera maxima:", rezultat["frontiera_maxima"])
    print("Timp CPU:", format(rezultat["timp_cpu"], ".6f"), "secunde")

    if rezultat["solutie_gasita"]:
        print("\nDrum solutie si tranzitii:")
        afiseaza_drum(rezultat["drum"])
        print("\nLabirint cu drumul gasit:")
        afiseaza_labirint(labirint, rezultat["drum"])

    print("=" * 60)
    print()
