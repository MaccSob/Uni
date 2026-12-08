import os
import re
import threading
import time

# ustawienia
KATALOG = "."
SLOWA = ["java", "python", "watek"]
LIMIT = 10
LICZBA_WATKOW = 3

# wspolne zmienne
liczniki = {slowo: 0 for slowo in SLOWA}
blokada = threading.Lock()
koniec = threading.Event()
kto_przekroczyl = None


def szukaj(pliki):
    """Funkcja watku: przeszukuje przydzielone pliki."""
    global kto_przekroczyl
    for sciezka in pliki:
        if koniec.is_set():
            return
        with open(sciezka, encoding="utf-8", errors="ignore") as f:
            for linia in f:
                if koniec.is_set():
                    return
                for wyraz in re.findall(r"\w+", linia.lower()):
                    if wyraz in liczniki:
                        with blokada:
                            if koniec.is_set():
                                return
                            liczniki[wyraz] += 1
                            if liczniki[wyraz] >= LIMIT and not koniec.is_set():
                                kto_przekroczyl = wyraz
                                koniec.set()
                time.sleep(0)  # oddaj procesor innym watkom
        time.sleep(0.01)


def main():
    pliki = [os.path.join(KATALOG, n) for n in os.listdir(KATALOG)
             if n.endswith(".txt")]

    # podzial plikow miedzy watki
    grupy = [pliki[i::LICZBA_WATKOW] for i in range(LICZBA_WATKOW)]
    watki = [threading.Thread(target=szukaj, args=(g,)) for g in grupy]

    for w in watki:
        w.start()
    for w in watki:
        w.join()

    print("Statystyka:")
    for slowo, ile in liczniki.items():
        print(f"{slowo}: {ile}")
    if kto_przekroczyl:
        print(f"Limit {LIMIT} osiagnelo slowo '{kto_przekroczyl}', watki zatrzymane.")
    else:
        print("Limit nie zostal osiagniety.")


if __name__ == "__main__":
    main()