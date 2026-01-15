N = int(input())
parzyste = []
for i in range(2, N*2+1, 2):
    parzyste.append(str(i)*(i - 1))
print(''.join(parzyste))