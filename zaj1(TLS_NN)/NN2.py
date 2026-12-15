import pandas as pd
from pathlib import Path
import random 
import time 


def tour_length(tour, d: pd.DataFrame) -> float:
    if len(tour) < 2:
        return 0
    total = 0
    for i in range(len(tour) - 1):
        u, v = tour[i], tour[i + 1]
        total += float(d.loc[u, v])
    total += float(d.loc[tour[-1], tour[0]])
    return total


def nearest_neighbor(d: pd.DataFrame, start, wejscie) -> list:
    miasta = list(d.index[:wejscie])
    trasa = [start]
    nieodw = set(miasta) - {start}
    while len(nieodw) > 0:
        ostatnie = trasa[-1]
        nast = min(nieodw, key=lambda c: float(d.loc[ostatnie, c]))
        trasa.append(nast)
        nieodw.remove(nast)

    return trasa


wejscie = input("Nr instancji: ")

BASE_DIR = Path(__file__).resolve().parent
df = pd.read_excel(BASE_DIR / f"Dane_TSP_{wejscie}.xlsx", index_col=0)

df = df.apply(pd.to_numeric, errors="coerce").fillna(0)
wejscie = int(wejscie)
df = df.iloc[:wejscie, :wejscie]

lengths = []
tours = []
for start_city in range(1, wejscie+1):
    tour = nearest_neighbor(df, start_city, wejscie)
    tours.append(tour)
    length = tour_length(tour, df)
    lengths.append(length)

best = lengths.index(min(lengths))
print("Najlepsza trasa NN:", tours[best])
pd.Series(tours[best]).to_clipboard(index=False)
print(f"Długość najlepszej trasy NN (start={tours[best][0]}): {lengths[best]}")
print(f"Długość średniej trasy NN: {sum(lengths)/len(lengths)}")
print(f"Długość najdłuższej trasy NN: {max(lengths)}")

checkpoint_length = int(input("Długość z solvera: "))
diff = lengths[best] - checkpoint_length
pct_diff = (diff / checkpoint_length) * 100 if checkpoint_length != 0 else 0.0
print(f"Rozwiązanie solvera: {checkpoint_length}")
print(f"Różnica (NN - solver): {diff:+.4f} ({pct_diff:+.2f}%)")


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

s = [1, 2, 3, 4, 5, 6]
print(swap(s, 2, 3))
print(invert(s, 1, 4))
print(insert(s, 1, 3))


def neighbourhood(s, move):
    n = len(s)
    if move == "insert":
        for i in range(n):
            for j in range(n):
                if i != j:
                    yield insert(s, i, j)
    elif move == "swap":
        for i in range(n-1):
            for j in range(i+1, n):
                yield swap(s, i, j)
    else:
        for i in range(n-1):
            for j in range(i+1, n):
                yield invert(s, i, j)

        
            
def hill_climbing(s, d, move):
    current = s
    current_len = tour_length(current, d)
    while True: 
        better = None
        for neighbour in neighbourhood(current, move):
            if tour_length(neighbour, d) < tour_length(current, d):
                better = neighbour
                break
        if better is None:
            return current, tour_length(current, d)
        else:
            current = better
            

def ihc(d, move, k):
    best = None
    best_len = None 
    for _ in range(k):
        start = random.sample(list(d.index), len(d))            
        tour, length = hill_climbing(start, d, move)
        if best is None or length < best_len:
            best = tour
            best_len = length
    return best, best_len  


random.seed(1)

for start_nr in range(1, 6):        # 5 różnych startów
    start = random.sample(list(df.index), len(df))
    print(f"Start {start_nr}: długość {tour_length(start, df)}")

    for move in ["swap", "insert", "invert"]:
        t0 = time.time()
        tour, length = hill_climbing(start, df, move)
        t = time.time() - t0
        print(f"   {move:7} {length:6.0f}   {t:.2f} s")