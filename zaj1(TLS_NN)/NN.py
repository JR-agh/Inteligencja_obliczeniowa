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


def nearest_neighbor(d: pd.DataFrame, start) -> list:
    miasta = list(d.index[:29])
    trasa = [start]
    nieodw = set(miasta) - {start}
    while len(nieodw) > 0:
        ostatnie = trasa[-1]
        nast = min(nieodw, key=lambda c: float(d.loc[ostatnie, c]))
        trasa.append(nast)
        nieodw.remove(nast)

    return trasa



BASE_DIR = Path(__file__).resolve().parent
df = pd.read_excel(BASE_DIR / "Przykład_TSP_29.xlsx", index_col=0)
df = df.apply(pd.to_numeric, errors="coerce").fillna(0)
df = df.iloc[:29, :29]
tour = nearest_neighbor(df, 1)
length = tour_length(tour, df)
best_city = 1
for start_city in range(2, 30):
    tour_temp = nearest_neighbor(df, start_city)
    length_temp = tour_length(tour_temp, df)
    if length_temp < length:
        best_city = start_city
        tour = tour_temp
        length = length_temp

print("Trasa NN:", tour)
pd.Series(tour).to_clipboard(index=False)
print(f"Długość trasy NN (start={best_city}): {length}")

checkpoint_length = 2026 

diff = length - checkpoint_length
pct_diff = (diff / checkpoint_length) * 100
print(f"Rozwiązanie solvera: {checkpoint_length}")
print(f"Różnica (NN - solver): {diff:+.4f} ({pct_diff:+.2f}%)")
