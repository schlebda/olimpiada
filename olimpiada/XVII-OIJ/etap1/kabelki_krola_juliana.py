N = int(input())
gniazdka = []
for i in range(2*N):
    gniazdka.append(list(map(int, input().split())))
gniazdka.sort()
for i in range(0, 2*N, 2):
    print(gniazdka[i][0], gniazdka[i][1], gniazdka[i+1][0], gniazdka[i+1][1])