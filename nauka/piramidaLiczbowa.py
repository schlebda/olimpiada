# Napisz program, który wyświetli piramidę liczbową o wysokości podanej przez użytkownika, na przykład dla wysokości 4:

# 1
# 2 2
# 3 3 3
# 4 4 4 4

wysokosc = int(input('podaj wysokosc\n'))
for i in range(1,wysokosc + 1):
    print(f"{i} " * i)