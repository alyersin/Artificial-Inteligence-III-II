import heapq
import json
import random
import time
from collections import deque


# Cerinta 3: clasa Nod incapsuleaza explicit o stare din spatiul de cautare
# impreuna cu parintele, actiunea care a generat nodul si costurile utile pentru BFS si A*.
class Nod:
    def __init__(self, stare, parinte=None, actiune=None, cost_g=0, h=0):
        self.stare = stare
        self.parinte = parinte
        self.actiune = actiune
        self.g = cost_g
        self.h = h
        self.f = cost_g + h

    def __lt__(self, altul):
        return self.f < altul.f



# Functii pentru citire, construire labirint si cautare cu BFS si A*.
MOVES = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1),
}


# Cerinta 1: datele de intrare sunt citite dintr-un fisier JSON primit ca argument.
def citeste_configuratie(cale_fisier):
    with open(cale_fisier, "r", encoding="utf-8") as fisier:
        return json.load(fisier)


# Construieste datele problemei; starile din cautare vor fi apoi reprezentate prin obiecte Nod.
def construieste_labirint(configuratie):
    rows = configuratie["rows"]
    cols = configuratie["cols"]
    start = (0, 0)
    goal = (rows - 1, cols - 1)
    rng = random.Random(configuratie.get("seed"))
    wall_probability = configuratie["wall_probability"]

    grid = []
    for r in range(rows):
        linie = []
        for c in range(cols):
            pozitie = (r, c)
            este_start_sau_goal = pozitie == start or pozitie == goal
            este_perete = not este_start_sau_goal and rng.random() <= wall_probability
            linie.append(1 if este_perete else 0)
        grid.append(linie)

    return {
        "rows": rows,
        "cols": cols,
        "grid": grid,
        "start": start,
        "goal": goal,
        "seed": configuratie.get("seed"),
        "wall_probability": wall_probability,
        "max_noduri_expandate": configuratie.get("max_noduri_expandate", 100000),
        "max_timp_sec": configuratie.get("max_timp_sec", 30.0),
        "max_adancime": configuratie.get("max_adancime", 10000),
    }


# Verifica daca o pozitie este in interiorul labirintului si nu este perete.
def este_valida(labirint, stare):
    r, c = stare
    if r < 0 or r >= labirint["rows"]:
        return False
    if c < 0 or c >= labirint["cols"]:
        return False
    return labirint["grid"][r][c] == 0


# Cerinta 6: testul de scop verifica daca starea curenta coincide cu pozitia finala.
def este_finala(labirint, stare):
    return stare == labirint["goal"]


# Cerinta 7: euristica folosita de A* este distanta Manhattan pana la scop.
def euristica_manhattan(labirint, stare):
    goal_r, goal_c = labirint["goal"]
    return abs(stare[0] - goal_r) + abs(stare[1] - goal_c)


# Cerinta 4 si 5: sunt generate toate tranzitiile valide, iar fiecare mutare are cost unitar 1.
def genereaza_succesori(labirint, stare):
    succesori = []
    for actiune, (dr, dc) in MOVES.items():
        stare_noua = (stare[0] + dr, stare[1] + dc)
        if este_valida(labirint, stare_noua):
            succesori.append((stare_noua, actiune, 1))
    return succesori


# Cerinta 3 si 9: drumul solutiei se reface urmarind lantul de parinti dintre obiectele Nod.
def reconstruieste_drum(nod_final):
    noduri_drum = []
    nod_curent = nod_final

    while nod_curent is not None:
        noduri_drum.append(nod_curent)
        nod_curent = nod_curent.parinte

    noduri_drum.reverse()

    pasi = []
    for index, nod in enumerate(noduri_drum):
        pasi.append(
            {
                "stare": nod.stare,
                "actiune": nod.actiune,
                "pas": index,
            }
        )

    return pasi


# Construieste un rezultat unitar, indiferent daca s-a gasit sau nu solutia.
def construieste_rezultat(
    algoritm,
    drum,
    noduri_explorate,
    noduri_generate,
    timp_cpu,
    frontiera_maxima,
    motiv_oprire,
):
    solutie_gasita = drum is not None
    return {
        "algoritm": algoritm,
        "solutie_gasita": solutie_gasita,
        "motiv_oprire": motiv_oprire,
        "drum": drum or [],
        "adancime_solutie": len(drum) - 1 if solutie_gasita else -1,
        "cost_total": len(drum) - 1 if solutie_gasita else -1,
        "noduri_explorate": noduri_explorate,
        "noduri_generate": noduri_generate,
        "timp_cpu": timp_cpu,
        "frontiera_maxima": frontiera_maxima,
    }


# Cerinta 8: algoritmul neinformat ales este BFS, iar frontiera contine obiecte Nod.
def bfs(labirint):
    start = labirint["start"]
    nod_start = Nod(start)
    frontiera = deque([nod_start])
    vizitate = {start}

    noduri_explorate = 0
    noduri_generate = 1
    frontiera_maxima = 1
    timp_start = time.perf_counter()

    while frontiera:
        timp_curent = time.perf_counter() - timp_start
        if timp_curent > labirint["max_timp_sec"]:
            return construieste_rezultat(
                "BFS",
                None,
                noduri_explorate,
                noduri_generate,
                timp_curent,
                frontiera_maxima,
                "Depasire limita de timp",
            )

        if noduri_explorate >= labirint["max_noduri_expandate"]:
            return construieste_rezultat(
                "BFS",
                None,
                noduri_explorate,
                noduri_generate,
                timp_curent,
                frontiera_maxima,
                "Depasire limita de noduri expandate",
            )

        nod_curent = frontiera.popleft()
        noduri_explorate += 1

        if este_finala(labirint, nod_curent.stare):
            drum = reconstruieste_drum(nod_curent)
            return construieste_rezultat(
                "BFS",
                drum,
                noduri_explorate,
                noduri_generate,
                time.perf_counter() - timp_start,
                frontiera_maxima,
                "Solutie gasita",
            )

        if nod_curent.g >= labirint["max_adancime"]:
            continue

        for stare_noua, actiune, cost in genereaza_succesori(labirint, nod_curent.stare):
            if stare_noua in vizitate:
                continue

            vizitate.add(stare_noua)
            nod_nou = Nod(
                stare=stare_noua,
                parinte=nod_curent,
                actiune=actiune,
                cost_g=nod_curent.g + cost,
            )
            frontiera.append(nod_nou)
            noduri_generate += 1

        frontiera_maxima = max(frontiera_maxima, len(frontiera))

    return construieste_rezultat(
        "BFS",
        None,
        noduri_explorate,
        noduri_generate,
        time.perf_counter() - timp_start,
        frontiera_maxima,
        "Nu exista solutie",
    )


# Cerinta 8: algoritmul informat ales este A*, care foloseste obiecte Nod si evaluarea f(n) = g(n) + h(n).
def a_star(labirint):
    start = labirint["start"]
    nod_start = Nod(start, cost_g=0, h=euristica_manhattan(labirint, start))
    frontiera = [(nod_start.f, 0, nod_start)]
    costuri = {start: 0}

    noduri_explorate = 0
    noduri_generate = 1
    frontiera_maxima = 1
    index_heap = 1
    timp_start = time.perf_counter()

    while frontiera:
        timp_curent = time.perf_counter() - timp_start
        if timp_curent > labirint["max_timp_sec"]:
            return construieste_rezultat(
                "A*",
                None,
                noduri_explorate,
                noduri_generate,
                timp_curent,
                frontiera_maxima,
                "Depasire limita de timp",
            )

        if noduri_explorate >= labirint["max_noduri_expandate"]:
            return construieste_rezultat(
                "A*",
                None,
                noduri_explorate,
                noduri_generate,
                timp_curent,
                frontiera_maxima,
                "Depasire limita de noduri expandate",
            )

        _, _, nod_curent = heapq.heappop(frontiera)
        cost_curent = costuri.get(nod_curent.stare)
        if cost_curent is None or nod_curent.g != cost_curent:
            continue

        noduri_explorate += 1

        if este_finala(labirint, nod_curent.stare):
            drum = reconstruieste_drum(nod_curent)
            return construieste_rezultat(
                "A*",
                drum,
                noduri_explorate,
                noduri_generate,
                time.perf_counter() - timp_start,
                frontiera_maxima,
                "Solutie gasita",
            )

        if nod_curent.g >= labirint["max_adancime"]:
            continue

        for stare_noua, actiune, cost in genereaza_succesori(labirint, nod_curent.stare):
            cost_nou = cost_curent + cost
            cost_vechi = costuri.get(stare_noua)

            if cost_vechi is not None and cost_nou >= cost_vechi:
                continue

            costuri[stare_noua] = cost_nou
            nod_nou = Nod(
                stare=stare_noua,
                parinte=nod_curent,
                actiune=actiune,
                cost_g=cost_nou,
                h=euristica_manhattan(labirint, stare_noua),
            )
            heapq.heappush(frontiera, (nod_nou.f, index_heap, nod_nou))
            index_heap += 1
            noduri_generate += 1

        frontiera_maxima = max(frontiera_maxima, len(frontiera))

    return construieste_rezultat(
        "A*",
        None,
        noduri_explorate,
        noduri_generate,
        time.perf_counter() - timp_start,
        frontiera_maxima,
        "Nu exista solutie",
    )
