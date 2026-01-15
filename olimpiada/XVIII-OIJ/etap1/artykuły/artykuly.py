N = int(input())
wynik = ''
N -= 1
ile_Z = N // 26
wynik += 'z' * ile_Z
ile_resty = N % 26
wynik += chr(ile_resty + ord('a'))
print(wynik)