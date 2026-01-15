A, B, C = map(int,input().split())
if A > B:
    wieksza = A
    mniejsza = B
else:
    wieksza = B
    mniejsza = A
nww = wieksza
while nww % mniejsza != 0:
    nww += wieksza
print(C // nww)