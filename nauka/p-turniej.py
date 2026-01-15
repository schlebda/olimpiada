x, y, z, t = map(int, input().split())
if x>y:
    a = x
else:
    a = y
if z>t:
    b = z
else:
    b = t
if a>b:
    print(a)
else:
    print(b)