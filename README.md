# Wyszukiwanie słów kluczowych w wielu wątkach

Prosty program stworzony na potrzeby zadania z zajęć na studiach, w Pythonie. Kilka wątków przeszukuje pliki `.txt` z folderu `teksty` i liczy, ile razy występują wybrane słowa. Kiedy któreś słowo dojdzie do limitu, wątki się zatrzymują i program wypisuje statystykę.

## Co jest potrzebne

Python 3 i nic więcej, bo użyte są tylko wbudowane biblioteki (`threading`, `os`, `re`, `time`).

## Pliki w projekcie

```
.
├── wyszukiwanie_prosty.py
├── README.md
└── teksty/
    └── teksty.txt
```

W folderze `teksty` mogą być dowolne pliki `.txt` z tekstem, np. słowami oddzielonymi przecinkami. Im więcej plików, tym lepiej widać pracę kilku wątków, bo każdy wątek dostaje część plików. Przy jednym pliku pracuje tylko jeden wątek.

## Ustawienia

Na początku `wyszukiwanie_prosty.py`:

```python
KATALOG = "teksty"                  # folder z plikami .txt
SLOWA = ["java", "python", "watek"] # słowa, które liczymy
LIMIT = 10                          # po tylu wystąpieniach program staje
LICZBA_WATKOW = 3                   # ile wątków uruchomić
```

Słowa z `SLOWA` muszą występować w plikach, żeby pojawiły się w statystyce.

## Uruchomienie

```
python wyszukiwanie_prosty.py
```

Przykładowy wynik:

```
Statystyka:
java: 10
python: 6
watek: 3
Limit 10 osiagnelo slowo 'java', watki zatrzymane.
```

## Jak działa program

1. Pliki z folderu są dzielone między wątki (`threading.Thread`).
2. Każdy wątek czyta swoje pliki linia po linii i wyciąga z nich słowa. Wielkość liter i znaki typu przecinek nie mają znaczenia.
3. Wspólny słownik `liczniki` jest aktualizowany pod blokadą `Lock`, żeby wątki sobie nie przeszkadzały.
4. Gdy któreś słowo osiągnie `LIMIT`, ustawiana jest flaga `Event`. Pozostałe wątki ją sprawdzają i kończą pracę (w Pythonie nie da się wątku zabić siłą, więc kończą się same).
5. Wątki oddają sobie procesor przez `time.sleep(0)` i krótkie `time.sleep(0.01)`, czyli to, co w Javie robi `yield()` i `sleep()`.
6. Na końcu program wypisuje liczniki i informację, które słowo przekroczyło limit.

## Treść zadania

Napisać program, który za pomocą niezależnych wątków będzie przeszukiwał zawartość plików tekstowych w zadanym katalogu, wyszukując określonych słów kluczowych. Centralny licznik słów jest aktualizowany przez wątki. Po osiągnięciu przez którekolwiek słowo wartości granicznej (np. 10) program zabija pozostałe wątki i przedstawia statystykę.

- a. Wątki tworzone przez `Runnable`, klasę `Thread` lub pulę wątków.
- b. Dostęp do zmiennych współdzielonych przez synchronizację.
- c. Współpraca wątków przy przydzielaniu czasu procesora (`sleep()`, `yield()`).
