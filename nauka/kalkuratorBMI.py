# Napisz program, który oblicza BMI (Body Mass Index) na podstawie wagi (w kg) i wzrostu (w m) podanych przez użytkownika.
# Program powinien wyświetlać odpowiednią kategorię:

# BMI < 18.5: "Niedowaga"
# BMI 18.5-24.9: "Waga prawidłowa"
# BMI 25.0-29.9: "Nadwaga"
# BMI >= 30.0: "Otyłość"

# BMI obliczamy według wzoru: BMI = waga / (wzrost * wzrost)

wzrost = int(input('podaj swój wzrost\n'))
waga = int(input('podaj swoją wage\n'))
BMI  =  waga / (wzrost/100 * wzrost/100)
if BMI < 18.5:
    print('Niedowaga')
elif BMI >= 18.5 and BMI <= 24.5:
    print('Waga prawidłowa')
elif BMI >= 25.0 and BMI <= 29.9:
    print('nadwaga')
else:
    print('Otyłość')
print(f'Twoje BMI wynosi {round(BMI, 1)}')