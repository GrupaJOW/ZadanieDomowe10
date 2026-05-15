import heapq
from collections import Counter

def huffman(tekst):
    czestotliwosci = Counter(tekst)
    licznik = len(czestotliwosci)

    #zliczanie znakow i stworzenie kopca
    kopiec = [[ile, i, znak, None, None] for i, (znak, ile) in enumerate(czestotliwosci.items())]
    heapq.heapify(kopiec)

    #zbudowanie drzewa laczac dwa najmniejsze wezly
    while len(kopiec) > 1:
        l = heapq.heappop(kopiec)
        p = heapq.heappop(kopiec)
        licznik += 1
        heapq.heappush(kopiec, [l[0] + p[0], licznik, None, l, p])

    #odczytanie kodu z drzewa
    kody = {}
    stos = [(kopiec[0], "")]
    while stos:
        (ile, _, znak, lewy, prawy), kod = stos.pop()
        if znak:
            kody[znak] = kod or "0"
        else:
            stos.append((lewy, kod + "0"))
            stos.append((prawy, kod + "1"))

    skompresowany = "".join(kody[z] for z in tekst)
    return kody, skompresowany


def oblicz_kompresje(tekst, skompresowany):
    oryginalne = len(tekst) * 8
    skompresowane = len(skompresowany)
    procent = (1 - skompresowane / oryginalne) * 100
    return oryginalne, skompresowane, procent


#Main
tekst = "This is an example sentence in English."
kody, skompresowany = huffman(tekst)
oryginalne, skompresowane, procent = oblicz_kompresje(tekst, skompresowany)

print(f"Orginalny tekst: '{tekst}'\n")
print("Kody Huffmana:")
for znak, kod in sorted(kody.items()):
    print(f"  '{'Spacja' if znak == ' ' else znak}': {kod}")

print(f"\nSkompresowany tekst:\n{skompresowany}")
print(f"\nOryginalny rozmiar:    {oryginalne} bitów")
print(f"Skompresowany rozmiar: {skompresowane} bitów")
print(f"Kompresja (%):             {procent:.2f}%")