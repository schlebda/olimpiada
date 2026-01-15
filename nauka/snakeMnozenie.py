import random
import time

questionsCounter = 0
times = []
name = input('Podaj swoje imię lub ksywkę:\n')
range = int(input('Wybierz zakres tabliczki mnożenia: \n'))
snakeRange = int(input('wybierz długosc węża:\n'))
startGame = time.time()
number1 = random.randint(4, 10)

while questionsCounter <= snakeRange:
    rand = random.randint(0, 2) # 0 - mnożenie, 1 - dzielenie
    if rand == 2:
        operation = 1
    else:
        operation = 0
    number2 = random.randint(5, 10)
    if number1 > 10 and operation == 0:
        operation = 1
    if operation == 1 and number1 == 1:
        operation = 0
    while operation == 0 and number1 * number2 > range:
        number2 = random.randint(3, 10)
    if operation == 0:
        print(f"podaj wynik mnożenia {number1} * {number2}")
        result = number1 * number2
    else:
        while number1 % number2 != 0 or number1 / number2 > 10:
            number2 = random.randint(2, 10)
        print(f"podaj wynik dzielenia {number1} : {number2}")
        result = number1 / number2
    number1 = int(result)
    start = time.time()
    questionsCounter += 1

    while True:
        answer = input()
        if answer == 'q':
            break
        if not answer.isdigit():
            print('niestety...nieudalo mi sie odczytac 😢 ', name)
        elif int(answer) == result:
            break
        else:
            print(f'niestety źle {name}, spróbuj jeszcze raz!')

    end = time.time()
    actualTime = end - start
    times.append(actualTime)
    print(f'dobrze Ci poszlo {name}!!! Czas odpowiedzi: {actualTime:.2f}s')

endGame = time.time()
print('Brawo skonczyłeś/aś węża !!! ')
print(f'A twój średni czas odpowiedzi to: {sum(times)/len(times):.2f}s')
print(f'Całkowity czas odpowiedzi to: {endGame-startGame:.2f}s')