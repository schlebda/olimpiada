startY, startX = input().split() # X - poziom ,Y - pion
liczba_ruchow = int(input())
ruchy = []

for i in range(liczba_ruchow):
    ruchy.append(input())
X = int(startX)
Y = ord(startY)-ord('a') + 1
czyWypadl = False
for ruch in ruchy:
    if ruch == 'G':
        Y += 1
    elif ruch == 'D':
        Y -= 1
    elif ruch == 'P':
        X += 1
    elif ruch == 'L':
        X -= 1
    if X > 8 or X < 1 or Y > 8 or Y < 1:
        czyWypadl = True
        break
if czyWypadl:
    print('NIE')
else:
    print('TAK')