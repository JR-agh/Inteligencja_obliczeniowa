# B3. Eksperymenty na instancjach projektowych

Każda konfiguracja uruchomiona 5 razy (ziarna 0–4). Ruch domyślny: invert.

## Wyniki dla konfiguracji z instrukcji

| Algorytm | Parametr = wartość | Instancja | min | średnia | czas [s] |
|---|---|---|---|---|---|
| SA | α = 0,9 | 48 | 11 146 | 11 326 | 0,10 |
| SA | α = 0,99 | 48 | 10 736 | 10 849 | 1,09 |
| TS | tabu = 10 | 48 | 10 653 | 10 888 | 0,79 |
| IHC | restarty = 10 | 48 | 10 671 | 10 759 | 3,40 |
| SA | α = 0,9 | 76 | 113 496 | 122 956 | 0,14 |
| SA | α = 0,99 | 76 | 109 277 | 110 706 | 1,83 |
| TS | tabu = 10 | 76 | 109 208 | 110 628 | 0,94 |
| IHC | restarty = 10 | 76 | 108 837 | 109 392 | 27,29 |
| SA | α = 0,9 | 127 | 155 221 | 165 363 | 0,22 |
| SA | α = 0,99 | 127 | 122 592 | 125 620 | 2,61 |
| TS | tabu = 10 | 127 | 127 416 | 128 731 | 3,28 |
| IHC | restarty = 10 | 127 | 120 267 | 121 684 | 1105,24 |

## Porównanie z NN i Solverem (laboratorium 1)

Najlepszy wynik każdego algorytmu ze wszystkich badanych konfiguracji. W nawiasie różnica względem Solvera.

| Instancja | NN | Solver | IHC | SA | TS |
|---|---|---|---|---|---|
| 48 | 12 012 | 11 011 | 10 671 (−3,1%) | **10 628 (−3,5%)** | 10 648 (−3,3%) |
| 76 | 130 921 | 112 728 | 108 837 (−3,5%) | 108 634 (−3,6%) | **108 396 (−3,8%)** |
| 127 | 133 971 | 139 154 | **120 267 (−13,6%)** | 120 487 (−13,4%) | 123 228 (−11,4%) |

## Wnioski

- Wszystkie trzy metaheurystyki są o 8–17% lepsze od NN i lepsze od Solvera na każdej instancji. Solver nie znalazł optimum (ograniczenie czasu).
- Najlepsze wyniki są zbliżone, ale SA i TS osiągają je w kilka sekund, a IHC na 127 miastach potrzebuje kilkunastu minut.
- Ruch invert jest najlepszy we wszystkich algorytmach, swap najgorszy.
- SA: α = 0,9 stygnie za szybko; α = 0,99–0,995 daje dobre wyniki. Większe L poprawia wynik kosztem czasu.
- TS: większa próbka sąsiedztwa i więcej iteracji poprawiają wynik; długość listy tabu ma mały wpływ.
- IHC: ograniczenie max_krokow do 50–200 przerywa wspinaczkę przed optimum lokalnym i daje bardzo złe trasy.
