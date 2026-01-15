ktora_liczba = int(input())
przedostatnia = 0
ostatnia = 1
for n in range(ktora_liczba):
    temp = ostatnia
    ostatnia = przedostatnia + ostatnia
    przedostatnia = temp
if ktora_liczba == 0:
    print(0)
else:
    print(ostatnia)