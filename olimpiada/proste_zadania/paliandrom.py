wyraz = input()
czy_palindrom = True
for i in range(len(wyraz)//2):
    if wyraz[i] !=  wyraz[len(wyraz) - i - 1]:
        czy_palindrom = False
        break
if czy_palindrom:
    print('TAK')
else:
    print('NIE')