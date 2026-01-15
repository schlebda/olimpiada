siedem = 'kolorowe jarmarki'
x = siedem[10]
print(x)

jedzenie = 'suchy chleb tylko to mi dajom'
imie = 'Bob'
kolor = 'bronzowy jak kupa'
zdanie = "Mam na imię {}, a mój ulubiony kolor to {}. Dziś na obiad zjem {}.".format(imie, kolor, jedzenie)
print(zdanie)

imie = 'osa'
print(imie[::-1].upper())

start = len(imie)//2-1
print(imie[start:start+3].upper())