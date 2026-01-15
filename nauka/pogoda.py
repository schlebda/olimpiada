# Stwórz listę z temperaturami (w stopniach Celsjusza) dla każdego dnia tygodnia. Oblicz i wyświetl:
#
# Najwyższą i najniższą temperaturę w tygodniu
# Średnią temperaturę
# Liczbę dni, w których temperatura była powyżej 20 stopni
# Listę dni (indeksów) posortowanych od najcieplejszego do najzimniejszego

temp = [0.5, 20.7, 10, 33.8, 33.9, 45, 29.9 ]
print('minimalna temperatura:',min(temp))
print('maksymalna temperatura:',max(temp))
srednia = sum(temp)/len(temp)
print('srednia',srednia)
counter = 0
for t in temp:
    if t > 20:
        counter += 1
print('dni powyzej 20 stopni', counter)
temp.sort(reverse = True)
print(temp)
