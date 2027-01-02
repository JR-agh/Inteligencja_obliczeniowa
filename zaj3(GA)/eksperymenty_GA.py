import random
import statistics
import time
from pathlib import Path
from GA import GA
from TS import wczytaj, tour_length

PLIK = Path(__file__).resolve().parent / "outputs_GA.txt"
URUCHOMIENIA = 5

# ustawienia podstawowe
PODSTAWOWE = {"N": 100, "G": 300, "p_c": 0.9, "p_m": 0.2, "k": 3, "e": 2,
              "selekcja": "turniej", "krzyzowanie": "OX", "mutacja": "invert"}

# co badamy
BADANE = {
    "N": [50, 100, 200, 300],
    "p_m": [0.05, 0.2, 0.5, 0.9],
    "selekcja": ["turniej", "ruletka f_max", "ranking", "ruletka 1/f"],
    "krzyzowanie": ["OX", "PMX", "CX"],
}


def zapisz(tekst):
    # wypisuje na ekran i dopisuje do pliku
    print(tekst)
    with open(PLIK, "a", encoding="utf-8") as plik:
        plik.write(tekst + "\n")


if __name__ == "__main__":
    for nr in [48, 76, 127]:
        D = wczytaj(nr)
        najlepsza = None

        zapisz(f"\n=== {nr} miast ===")
        zapisz("parametr | wartosc | min | srednia | odchylenie | czas [s]")

        for parametr in BADANE:
            for wartosc in BADANE[parametr]:
                # kopiujemy ustawienia i zmieniamy jedno
                ustawienia = PODSTAWOWE.copy()
                ustawienia[parametr] = wartosc

                wyniki = []
                start = time.time()
                for seed in range(1, URUCHOMIENIA + 1):
                    random.seed(seed)
                    trasa = GA(D, **ustawienia)
                    wyniki.append(tour_length(trasa, D))

                    # zapamiętujemy najlepszą trasę
                    if najlepsza is None or tour_length(trasa, D) < tour_length(najlepsza, D):
                        najlepsza = trasa
                czas = (time.time() - start) / URUCHOMIENIA

                srednia = sum(wyniki) / len(wyniki)
                odchylenie = statistics.stdev(wyniki)
                zapisz(f"{parametr} | {wartosc} | {min(wyniki):.0f} | {srednia:.0f} | {odchylenie:.0f} | {czas:.2f}")

        zapisz(f"Najlepsza dlugosc: {tour_length(najlepsza, D):.2f}")
        zapisz(f"Poprawna: {sorted(najlepsza) == list(range(nr))}")
        zapisz(f"Trasa (miasta od 1): {[miasto + 1 for miasto in najlepsza]}")