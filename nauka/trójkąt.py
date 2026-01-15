# Napisz program, który pobiera długości trzech boków i sprawdza, czy można z nich utworzyć trójkąt. Aby utworzyć trójkąt, suma długości dowolnych dwóch boków musi być większa od długości trzeciego boku.
a = int(input('podaj liczbe\n'))
b = int(input('podaj liczbe\n'))
c = int(input('podaj liczbe\n'))
if a + b > c and b + c > a and a + c > b:
    print('to jest trójkąt')
else:
    print('to nie jest trójkąt')

