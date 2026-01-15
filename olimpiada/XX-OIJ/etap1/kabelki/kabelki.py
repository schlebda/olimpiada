N = int(input())
spulzendne = []
for n in range(2*N):
    spulzendne.append(list(map(int,input().split())))
spulzendne.sort()
for i in range(0, 2 * N, 2):
    print(spulzendne[i][0],spulzendne[i][1],spulzendne[i+1][0],spulzendne[i+1][1])
