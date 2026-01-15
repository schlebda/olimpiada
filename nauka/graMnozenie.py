import random
import time

questionsCounter = 0
counter = 0
times = []
name = input('Podaj swoje imię lub ksywkę: ')
range = int(input('Wybierz zakres tabliczki mnożenia: '))
while True:
    while True:
        number1 = random.randint(2, 10)
        number2 = random.randint(2, 10)
        if number1 * number2 <= range:
            break
    print(f"podaj wynik mnożenia {number1} x {number2}")
    start = time.time()
    answer = input()
    end = time.time()
    actualTime = end - start
    times.append(actualTime)
    if answer == 'q':
        break
    questionsCounter += 1
    if not answer.isdigit():
        print('niestety...nieudalo mi sie odczytac 😢 ', name)
    elif int(answer) == number1 * number2:
        counter += 1
        print(f'dobrze Ci poszlo {name}!!! Czas odpowiedzi: {actualTime:.2f}s')
    else:
        print(f'niestety źle {name}, prawidłowa odpowiedz to: {number1 * number2}, Czas odpowiedzi: {actualTime:.2f}s')
print(f"{name}, twój wynik to: {counter}/{questionsCounter}, czyli {counter / questionsCounter * 100:.2f}% dobrze")
print(f'A twój średni czas odpowiedzi to: {sum(times)/len(times):.2f}s')