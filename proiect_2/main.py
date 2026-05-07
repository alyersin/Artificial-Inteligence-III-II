import sys

from display import afiseaza_labirint, afiseaza_rezultat
from search import a_star, bfs, citeste_configuratie, construieste_labirint

# Cerinta 1 si 2: programul primeste fisierul de input din linia de comanda.
# Exemplele cerute pentru rulare sunt input_usor.json, input_fara_solutie.json si input_greu.json.
# Cerinta 8 si 9: de aici se lanseaza BFS si A*, apoi se afiseaza rezultatele pentru fiecare rulare.
def main():
    if len(sys.argv) < 2:
        print("Utilizare: python main.py input_usor.json")
        return

    cale_input = sys.argv[1]
    configuratie = citeste_configuratie(cale_input)
    labirint = construieste_labirint(configuratie)

    print()
    print("Problema labirintului")
    print("Fisier input:", cale_input)
    print("Dimensiune:", labirint["rows"], "x", labirint["cols"])
    print("Probabilitate pereti:", labirint["wall_probability"])
    print("Seed:", labirint["seed"])
    print("Max noduri expandate:", labirint["max_noduri_expandate"])
    print("Max timp sec:", labirint["max_timp_sec"])
    print("Max adancime:", labirint["max_adancime"])
    print()
    print("Labirint generat:")
    afiseaza_labirint(labirint)

    rezultat_bfs = bfs(labirint)
    rezultat_astar = a_star(labirint)

    afiseaza_rezultat(labirint, rezultat_bfs)
    afiseaza_rezultat(labirint, rezultat_astar)


if __name__ == "__main__":
    main()
