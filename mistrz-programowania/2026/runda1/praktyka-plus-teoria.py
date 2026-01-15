n = int(input())
tab = []
elektrownie = list(map(int,input().split()))
suma = sum(elektrownie)
for i in range(n):
    tab.append(suma - elektrownie[i])
print(' '.join(map(str, tab)))