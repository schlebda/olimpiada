N = int(input())
dni = list(input())
wyjscie = []
i = 0
while i < N:
    if dni[i] == 'S':
        wyjscie.append('.')
        i += 1
    else:
        counter = 0
        j = i
        while j < N and dni[j] == 'D':
            counter += 1
            j +=1
        for k in range(counter):
            if counter <= 2:
                wyjscie.append('K')
            elif counter <= 4:
                wyjscie.append('S')
            else:
                wyjscie.append('D')
        i += counter
print(''.join(wyjscie))