import pandas as pd
from pathlib import Path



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
