from decimal import Decimal

N,M,K  = map(Decimal, input().split())
while K > 0 and M > 0 and N > 0:
    if N > 2*M:
        N = N-2 * M
        M = 2 * M
    else:
        M = M + N / 2
        N = 0
    K-=1
print(f"{M:.1f}")
