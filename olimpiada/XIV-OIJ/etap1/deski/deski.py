N = int(input())
dlugosci = list(map(int,input().split()))
if len(dlugosci) < 4:
    print(0)
    exit(0)
dlugosci.sort(reverse=True)
odpowiednia_deska = dlugosci[3]
pole = odpowiednia_deska ** 2
print(pole)

