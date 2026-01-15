N = int(input())
liczby = list(map(int,input().split()))
iloczyn = liczby[0]
for i in range(len(liczby)-1):
    iloczyn = iloczyn * liczby[i+1]
if iloczyn % 6 == 0:
    print('TAK')
else:
    print('NIE')