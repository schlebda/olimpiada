# Napisz program, który poprosi użytkownika o podanie 5 ocen (liczby od 1 do 6), zapisze je w liście, a następnie wyświetli:
#
# Wszystkie oceny
# Najwyższą ocenę
# Najniższą ocenę
# Średnią ocen
# Ile razy wystąpiła ocena 5


# oceny = list(map(int, input('Podaj 5 ocen od 1 do 6\n').split()))
oceny = [5, 6, 5, 5, 5, 6]
counter = 0
print('twoje wszystkie oceny')
for i in oceny:
    if i == 5:
        counter += 1
    print(i)
print('najwienksza ocena')
print(max(oceny))
print('najmniejsza ocena')
print(min(oceny))
srednia = sum(oceny)/len(oceny)
print('srednia ocen',srednia)
print('liczba "5" wystąpila', counter)


