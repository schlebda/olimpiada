# Napisz program, który wyświetli wszystkie liczby parzyste z zakresu od 1 do 20 (włącznie) za pomocą pętli for i instrukcji warunkowej.


liczby = list(range(1, 21))
for i in liczby:
    if i % 2 == 0:
        print(i)