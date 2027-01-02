import random
import sys
sys.path.append("zaj2(IHS_SA_TS)")
from TS import wczytaj, tour_length, RUCHY


def turniej(trasy, dlugosci, k):
    # losowanie k różnych numerów tras
    numery = random.sample(range(len(trasy)), k)

    # szukamy najkrótszej z wylosowanych
    najlepszy = numery[0]
    for numer in numery:
        if dlugosci[numer] < dlugosci[najlepszy]:
            najlepszy = numer

    return trasy[najlepszy]

def ruletka(trasy, dlugosci, wersja):
    if wersja == "1/f":
        wagi = [1/f for f in dlugosci]
    else:
        f_max = max(dlugosci)
        f_min = min(dlugosci)
        eps = 0.05 * (f_max - f_min) + 0.000001
        wagi = [f_max - f + eps for f in dlugosci]
        
    return random.choices(trasy, weights = wagi)[0]    
    
def ranking(trasy, s):
    
    N = len(trasy)
    wagi = []
    for miejsce in range(N):
        waga = s - (2*s - 2) * miejsce / (N - 1)
        wagi.append(waga)
        
    return random.choices(trasy, weights = wagi)[0]


def OX(rodzic1, rodzic2, poczatek, koniec):
    n = len(rodzic1)
    dziecko = [-1] * n

    # kopiujemy kawałek z rodzica 1
    for i in range(poczatek, koniec + 1):
        dziecko[i] = rodzic1[i]

    # zaczynamy od miejsca za kawałkiem
    miejsce = (koniec + 1) % n

    for i in range(n):
        # bierzemy kolejne miasto z rodzica 2
        miasto = rodzic2[(koniec + 1 + i) % n]

        # jeśli nie ma go w dziecku, wpisujemy
        if miasto not in dziecko:
            dziecko[miejsce] = miasto
            miejsce = (miejsce + 1) % n

    return dziecko

def PMX(rodzic1, rodzic2, poczatek, koniec):
    n = len(rodzic1)
    dziecko = [-1] * n 
    
    # kopiujemy kawałek z rodzica 1 
    for i in range(poczatek, koniec + 1):
        dziecko[i] = rodzic1[i]
    kawalek = rodzic1[poczatek:koniec + 1]
    
    # pozostale miejsca
    for i in range(n):
        if i < poczatek or i > koniec:
            miasto = rodzic2[i]
            
            while miasto in kawalek:
                miejsce = rodzic1.index(miasto)
                miasto = rodzic2[miejsce]
            
            dziecko[i] = miasto
    
    return dziecko

def CX(rodzic1, rodzic2): 
    n = len(rodzic1)
    dziecko = [-1] * n 
    
    # skaczemy aż trafimy na miejsce, na którym już byliśmy 
    miejsce = 0
    while dziecko[miejsce] == -1:
        dziecko[miejsce] = rodzic1[miejsce]
        miasto = rodzic2[miejsce]
        miejsce = rodzic1.index(miasto)
    
    # puste miejsca  
    for i in range(n):
        if dziecko[i] == -1:
            dziecko[i] = rodzic2[i]
    
    return dziecko 



def wybierz_rodzica(populacja, dlugosci, selekcja, k, s):
    if selekcja == "turniej":
        return turniej(populacja, dlugosci, k)
    elif selekcja == "ruletka 1/f":
        return ruletka(populacja, dlugosci, "1/f")
    elif selekcja == "ruletka f_max":
        return ruletka(populacja, dlugosci, "f_max")
    elif selekcja == "ranking":
        return ranking(populacja, s)
    


def utworz_potomka(populacja, dlugosci, k, p_c, p_m, selekcja, s, krzyzowanie, mutacja):
    n = len(populacja[0])

    # selekcja
    rodzic1 = wybierz_rodzica(populacja, dlugosci, selekcja, k, s)
    rodzic2 = wybierz_rodzica(populacja, dlugosci, selekcja, k, s)

    # krzyżowanie
    if random.random() < p_c:
        poczatek, koniec = sorted(random.sample(range(n), 2))
        if krzyzowanie == "OX":
            potomek = OX(rodzic1, rodzic2, poczatek, koniec)
        elif krzyzowanie == "PMX":
            potomek = PMX(rodzic1, rodzic2, poczatek, koniec)
        elif krzyzowanie == "CX":
            potomek = CX(rodzic1, rodzic2)
    else:
        potomek = rodzic1.copy()

    # mutacja
    if random.random() < p_m:
        i, j = sorted(random.sample(range(n), 2))
        potomek = RUCHY[mutacja](potomek, i, j)

    return potomek


def GA(D, N, G, p_c, p_m, k, e, selekcja="turniej", s=1.5, krzyzowanie="OX", mutacja="invert"):
    n = len(D)

    # losujemy N tras
    populacja = []
    for _ in range(N):
        trasa = random.sample(range(n), n)
        populacja.append(trasa)

    # szukamy najkrótszej trasy
    najlepsza = populacja[0]
    for trasa in populacja:
        if tour_length(trasa, D) < tour_length(najlepsza, D):
            najlepsza = trasa

    # powtarzamy G pokoleń
    for _ in range(G):
        # układamy trasy od najkrótszej do najdłuższej
        populacja.sort(key=lambda trasa: tour_length(trasa, D))
        dlugosci = [tour_length(trasa, D) for trasa in populacja]

        # elita: e najkrótszych przechodzi bez zmian
        nowa = populacja[:e]

        # resztę miejsc zajmują potomkowie
        while len(nowa) < N:
            potomek = utworz_potomka(populacja, dlugosci, k, p_c, p_m, selekcja, s, krzyzowanie, mutacja)
            nowa.append(potomek)

        # nowe pokolenie zastępuje stare
        populacja = nowa

        # czy jest coś krótszego niż do tej pory?E
        for trasa in populacja:
            if tour_length(trasa, D) < tour_length(najlepsza, D):
                najlepsza = trasa

    return najlepsza

if __name__ == "__main__":
    # GA na 29 miastach, 10 uruchomień
    D = wczytaj(29)
    wyniki = []

    for seed in range(1, 11):
        random.seed(seed)
        trasa = GA(D, N=100, G=300, p_c=0.9, p_m=0.2, k=3, e=2)
        dlugosc = tour_length(trasa, D)
        wyniki.append(dlugosc)
        print("uruchomienie", seed, "| dlugosc:", dlugosc,
              "| poprawna:", sorted(trasa) == list(range(29)))

    print("Min:", min(wyniki))
    print("Srednia:", sum(wyniki) / len(wyniki))

