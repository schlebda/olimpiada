krol_X, krol_Y = list(input())
cel_X, cel_Y = list(input())
krol_X = ord(krol_X) - ord('a') + 1
cel_X = ord(cel_X) - ord('a') + 1
cel_Y = int(cel_Y)
krol_Y = int(krol_Y)
droga = []

while krol_Y != cel_Y or krol_X != cel_X:
    kierunek = ''
    if cel_Y - krol_Y > 0:
        krol_Y += 1
        kierunek = 'N'
    elif cel_Y - krol_Y < 0:
        krol_Y -= 1
        kierunek = 'S'
    if cel_X - krol_X > 0:
        krol_X += 1
        kierunek += 'E'
    elif cel_X - krol_X < 0:
        krol_X -= 1
        kierunek += 'W'
    droga.append(kierunek)
print(len(droga))
print(' '.join(droga))