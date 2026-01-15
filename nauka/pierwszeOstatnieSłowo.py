# Zadanie 2.2: Pierwsze słowo, ostatnie słowo
# Napisz program, który poprosi użytkownika o wpisanie zdania, a następnie wyświetli pierwsze i ostatnie słowo tego zdania.

print('PODAJ ZDANIE:')
zdanie = input()
slowa = zdanie.split()
print(slowa[0], slowa[-1])