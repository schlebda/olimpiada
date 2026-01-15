import math

# # # Zamiana kodu ASCII na literę
# stala prendkosc (bez wzglendu na nic
# # # litera = chr(65)  # 'A'
# # # litera = chr(97)  # 'a'
# #
# # # Przykład: następna litera w alfabecie
# # litera = 'a'
# # nastepna = chr(ord(litera) + 1)  # 'b'
#
# # Dodawanie elementów
# liczby.append(7)    # Dodaje 7 na koniec listy
# liczby.append(2)    # Dodaje 2 na koniec listy
#
# # Wypisz liczby od 0 do 4
# for i in range(5):
#     print(i)  # 0, 1, 2, 3, 4
#
# # Wypisz liczby od 1 do 5
# for i in range(1, 6):
#     print(i)  # 1, 2, 3, 4, 5
#
# # Co trzecia liczba od 0 do 10
# for i in range(0, 11, 3):
#     print(i)  # 0, 3, 6, 9
#
# # Liczby malejąco
# for i in range(10, 0, -1):
#     print(i)  # 10, 9, 8, ..., 1
# Pętla while

# Przykład - dzielenie przez 2


# for i in range(5):
#     if i == 2:
#         continue  # Pomiń resztę i przejdź do następnego i
#     print(i)

# napis='NAPIS'
# for znak in napis:
#     print(znak)
#
# print(math.exp(9))

ile = 0
liczby = [5, 3, 2, 9, 5, 2, 9, 3, 1, 7]
for i in range(len(liczby)):
    for j in range(i+1, len(liczby)):
        if (liczby[i] + liczby[j]) % 2 == 0:
            ile += 1
print(ile)

p =