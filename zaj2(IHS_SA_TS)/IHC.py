import random
import time

from TS import wczytaj, tour_length, RUCHY, wszystkie_ruchy


def hill_climbing(start, d, move, max_krokow):
    ruch = RUCHY[move]
    pary = wszystkie_ruchy(len(start), move)

    current = start
    current_len = tour_length(current, d)
    kroki = 0
    while max_krokow is None or kroki < max_krokow:
        poprawa = False
        for (i, j) in pary:
            sasiad = ruch(current, i, j)
            dl = tour_length(sasiad, d)
            if dl < current_len:
                current = sasiad
                current_len = dl
                poprawa = True
                break
        if not poprawa:
            break
        kroki += 1
    return current, current_len


def ihc(d, move, k, max_krokow):
    n = len(d)
    best = None
    best_len = None
    for _ in range(k):
        start = random.sample(range(n), n)
        tour, length = hill_climbing(start, d, move, max_krokow)
        if best is None or length < best_len:
            best = tour
            best_len = length
    return best, best_len


if __name__ == "__main__":
    nr = int(input("Nr instancji (29/48/76/127): "))
    d = wczytaj(nr)

    POWTORZENIA = 5
    DOMYSLNE = {"move": "invert", "k": 5, "max_krokow": None}
    BADANE = {
        "move": ["swap", "insert", "invert"],
        "k": [1, 2, 5, 10],
        "max_krokow": [50, 100, 200, None],
    }

    print(f"{'parametr':11}{'wartosc':>9}{'min':>12}{'srednia':>12}{'czas [s]':>10}")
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
                t0 = time.time()
                tour, length = ihc(d, p["move"], p["k"], p["max_krokow"])
                czasy.append(time.time() - t0)
                wyniki.append(length)
                if najlepsza is None or length < najlepsza_len:
                    najlepsza, najlepsza_len = tour, length
            print(f"{param:11}{str(w):>9}{min(wyniki):>12.0f}"
                  f"{sum(wyniki)/len(wyniki):>12.0f}{sum(czasy)/len(czasy):>10.2f}")

    print("Najlepsza dlugosc IHC:", round(najlepsza_len, 2))
    print("Najlepsza trasa IHC (miasta od 1):", [m + 1 for m in najlepsza])