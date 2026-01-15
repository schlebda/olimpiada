# Napisz program, który sprawdza, czy podany przez użytkownika rok jest rokiem przestępnym. Rok jest przestępny, jeśli:
#
# Jest podzielny przez 4, ale nie przez 100, LUB
# Jest podzielny przez 400

rok = int(input('podaj rok:\n'))
if (rok % 4 == 0 and rok % 100 != 0) or rok % 400 == 0:
    print('rok jest przestępny')
else:
    print('ten rok nie jest przestępny nivea ®')
