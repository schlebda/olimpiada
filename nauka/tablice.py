#append
owoce = ["jabłko", "banan", "truskawka"]
print("Przed:", owoce)
owoce.append("malina")
print("Po append:", owoce)

#inport
owoce = ["jabłko", "banan", "truskawka"]
print("Przed:", owoce)
owoce.insert(1, "kiwi")
print("Po insert:", owoce)

owoce = ["jabłko", "banan", "truskawka", "banan"]
print("Przed:", owoce)
owoce.remove("banan")
print("Po remove:", owoce)

owoce = ["jabłko", "banan", "truskawka", "gruszka"]
print("Przed:", owoce)
del owoce[1]
print("Po del:", owoce)


owoce = ["jabłko", "banan", "truskawka", "gruszka"]
print("Przed:", owoce)
usuniety_owoc = owoce.pop(2)
print("Usunięty owoc:", usuniety_owoc)
print("Po pop:", owoce)
ostatni = owoce.pop()
print("Ostatni usunięty:", ostatni)
print("Po pop bez argumentu:", owoce)

lista = [1, 2, 3]
powtorzona = lista * 3
print("Powtórzona lista:", powtorzona)

liczby = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Pobierz elementy od indeksu 2 do 5 (bez 5)
fragment1 = liczby[2:5]
print("Fragment [2:5]:", fragment1)  # [2, 3, 4]

# Pobierz elementy od początku do indeksu 4 (bez 4)
fragment2 = liczby[:4]
print("Fragment [:4]:", fragment2)  # [0, 1, 2, 3]

# Pobierz elementy od indeksu 6 do końca
fragment3 = liczby[6:]
print("Fragment [6:]:", fragment3)  # [6, 7, 8, 9]

# Pobierz co drugi element
fragment4 = liczby[::2]
print("Fragment [::2]:", fragment4)  # [0, 2, 4, 6, 8]

# Pobierz elementy w odwrotnej kolejności
fragment5 = liczby[::-1]
print("Fragment [::-1]:", fragment5)  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]