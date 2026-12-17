import random
import math
import time

from TS import wczytaj, tour_length, RUCHY


def losowy_ruch(n):
    i, j = random.sample(range(n), 2)
    return min(i, j), max(i, j)


def temperatura_poczatkowa(d, move, proby=100):
    n = len(d)
    ruch = RUCHY[move]
    pogorszenia = []
    for _ in range(proby):
        s = random.sample(range(n), n)
        i, j = losowy_ruch(n)
        delta = tour_length(ruch(s, i, j), d) - tour_length(s, d)
        if delta > 0:
            pogorszenia.append(delta)
    srednia = sum(pogorszenia) / len(pogorszenia)
    return -srednia / math.log(0.8)


def simulated_annealing(start, d, move, T0, alfa, L, T_min):
    ruch = RUCHY[move]
    n = len(start)

    current = start
    current_len = tour_length(current, d)
    best = current
    best_len = current_len

    T = T0
    while T > T_min:
        for _ in range(L):
            i, j = losowy_ruch(n)
            nowa = ruch(current, i, j)
            nowa_len = tour_length(nowa, d)
            delta = nowa_len - current_len

            if delta <= 0 or random.random() < math.exp(-delta / T):
                current = nowa
                current_len = nowa_len

            if current_len < best_len:
                best = current
                best_len = current_len

        T = alfa * T

    return best, best_len


if __name__ == "__main__":
    nr = int(input("Nr instancji (29/48/76/127): "))
    d = wczytaj(nr)
    n = len(d)

    POWTORZENIA = 5
    T_MIN = 1
    DOMYSLNE = {"move": "invert", "alfa": 0.99, "L": 100}
    BADANE = {
        "move": ["swap", "insert", "invert"],
        "alfa": [0.9, 0.95, 0.99, 0.995],
        "L": [50, 100, 200, 400],
    }

    T0_dla_ruchu = {}
    for move in BADANE["move"]:
        random.seed(0)
        T0_dla_ruchu[move] = temperatura_poczatkowa(d, move)

    print(f"{'parametr':10}{'wartosc':>9}{'min':>12}{'srednia':>12}{'czas [s]':>10}")
    najlepsza = None
    najlepsza_len = None
    for param, wartosci in BADANE.items():
        for w in wartosci:
            p = dict(DOMYSLNE)
            p[param] = w
            T0 = T0_dla_ruchu[p["move"]]
            wyniki = []
            czasy = []
            for seed in range(POWTORZENIA):
                random.seed(seed)
                start = random.sample(range(n), n)
                t0 = time.time()
                tour, length = simulated_annealing(start, d, p["move"], T0, p["alfa"], p["L"], T_MIN)
                czasy.append(time.time() - t0)
                wyniki.append(length)
                if najlepsza is None or length < najlepsza_len:
                    najlepsza, najlepsza_len = tour, length
            print(f"{param:10}{str(w):>9}{min(wyniki):>12.0f}"
                  f"{sum(wyniki)/len(wyniki):>12.0f}{sum(czasy)/len(czasy):>10.2f}")

    print("Najlepsza dlugosc SA:", round(najlepsza_len, 2))
    print("Najlepsza trasa SA (miasta od 1):", [m + 1 for m in najlepsza])