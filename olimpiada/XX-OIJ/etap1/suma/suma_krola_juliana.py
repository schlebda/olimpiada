A, B, C = map(int, input().split())
print('TAK')
if (A + B) % 2 == 0:
    print(f'{A} {B}')
elif (A + C) % 2 == 0:
    print(f'{A} {C}')
else:
    print(f'{B} {C}')