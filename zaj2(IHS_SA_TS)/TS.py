import pandas as pd
from pathlib import Path
import random
import time


def wczytaj(nr):
    folder = Path(__file__).resolve().parent.parent / "zaj1(TLS_NN)"
    df = pd.read_excel(folder / f"Dane_TSP_{nr}.xlsx", index_col=0)
    df = df.apply(pd.to_numeric, errors="coerce").fillna(0)
    df = df.iloc[:nr, :nr]
    return df.values.tolist()


def tour_length(tour, d):
    total = 0
    for k in range(len(tour) - 1):
        total += d[tour[k]][tour[k + 1]]
    total += d[tour[-1]][tour[0]]
    return total


def swap(s, i, j):
    s2 = s.copy()
    s2[i], s2[j] = s[j], s[i]
    return s2

def insert(s, i, j):
    if i < j:
        s2 = s[:i] + s[i+1:j+1] + [s[i]] + s[j+1:]
    else:
        s2 = s[:j] + [s[i]] + s[j:i] + s[i+1:]
    return s2

def invert(s, i, j):
    s2 = s[:i] + list(reversed(s[i:j+1])) + s[j+1:]
    return s2

RUCHY = {"swap": swap, "insert": insert, "invert": invert}


def wszystkie_ruchy(n, move):
    if move == "insert":
        return [(i, j) for i in range(n) for j in range(n) if i != j]
    return [(i, j) for i in range(n - 1) for j in range(i + 1, n)]


def tabu_search(start, d, move, iteracje, dl_tabu, probka):
    ruch = RUCHY[move]
    pary = wszystkie_ruchy(len(start), move)

    current = start
    best = start
    best_len = tour_length(start, d)
    tabu = []

    for _ in range(iteracje):
        if probka is not None and probka < len(pary):
            kandydaci = random.sample(pary, probka)
        else:
            kandydaci = pary

        best_sasiad = None
        best_sasiad_len = None
        best_para = None
        for (i, j) in kandydaci:
            sasiad = ruch(current, i, j)
            dl = tour_length(sasiad, d)
            para = (min(i, j), max(i, j))
            if para in tabu and dl >= best_len:
                continue
            if best_sasiad is None or dl < best_sasiad_len:
                best_sasiad = sasiad
                best_sasiad_len = dl
                best_para = para

        if best_sasiad is None:
            continue

        current = best_sasiad
        tabu.append(best_para)
        if len(tabu) > dl_tabu:
            tabu.pop(0)

        if best_sasiad_len < best_len:
            best = best_sasiad
            best_len = best_sasiad_len

    return best, best_len


if __name__ == "__main__":
    nr = int(input("Nr instancji (29/48/76/127): "))
    d = wczytaj(nr)
    n = len(d)

    POWTORZENIA = 5
    DOMYSLNE = {"move": "invert", "dl_tabu": 10, "iteracje": 300, "probka": 300}
    BADANE = {
        "move": ["swap", "insert", "invert"],
        "dl_tabu": [5, 10, 20, 50],
        "iteracje": [100, 200, 300, 500],
        "probka": [50, 100, 300, 600],
    }

    print(f"{'parametr':10}{'wartosc':>9}{'min':>12}{'srednia':>12}{'czas [s]':>10}")
    najlepsza = None
    najlepsza_len = None
    for param, wartosci in BADANE.items():
        for w in wartosci:
            p = dict(DOMYSLNE)
            p[param] = w
            wyniki = []
            czasy = []
            for seed in range(POWTORZENIA):
                random.seed(seed)
                start = random.sample(range(n), n)
                t0 = time.time()
                tour, length = tabu_search(start, d, p["move"], p["iteracje"], p["dl_tabu"], p["probka"])
                czasy.append(time.time() - t0)
                wyniki.append(length)
                if najlepsza is None or length < najlepsza_len:
                    najlepsza, najlepsza_len = tour, length
            print(f"{param:10}{str(w):>9}{min(wyniki):>12.0f}"
                  f"{sum(wyniki)/len(wyniki):>12.0f}{sum(czasy)/len(czasy):>10.2f}")

    print("Najlepsza dlugosc TS:", round(najlepsza_len, 2))
    print("Najlepsza trasa TS (miasta od 1):", [m + 1 for m in najlepsza])