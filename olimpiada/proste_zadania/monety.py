K = int(input())
cyfry = list(map(int,str(K)))
monety_grosze = [500, 200, 100, 50, 20, 10, 5, 2, 1]
liczba_monet = 0
while K != 0:
    for moneta in monety_grosze:
        if moneta <= K:
            liczba_monet += 1
            K  -= moneta
            break
print(liczba_monet)