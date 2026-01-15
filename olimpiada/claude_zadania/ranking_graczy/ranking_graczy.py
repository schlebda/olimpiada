import heapq

N = int(input())
graczeMin = []
graczeMax = []
for i in range(N):
    zdarzenie = input()
    if zdarzenie.startswith('USUN'):
        if len(graczeMin) > 0:
            heapq.heappop(graczeMin)
    else:
        numer_gracza = int(zdarzenie.split()[1])
        heapq.heappush(graczeMin, numer_gracza)
        heapq.heappush(graczeMax, -numer_gracza)
print(len(graczeMin))
if len(graczeMin) == 0:
    print(-1)
    print(-1)
else:
    print(graczeMin[0])
    print(-graczeMax[0])