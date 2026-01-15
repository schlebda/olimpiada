# Napisz funkcję oblicz_bmi(waga, wzrost), która oblicza i wyświetla BMI osoby. BMI = waga / (wzrost × wzrost).
# Funkcja powinna wyświetlić wagę, wzrost i obliczone BMI.

def obliczBmi(waga, wzrost):
    bmi = waga/wzrost * wzrost
    print(bmi)
obliczBmi(15,110)