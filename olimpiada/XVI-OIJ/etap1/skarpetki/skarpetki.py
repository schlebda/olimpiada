skarpety = input()
C_counter = 0
B_counter = 0
for skarpeta in skarpety:
    if skarpeta == 'C':
        C_counter += 1
    elif skarpeta == 'B':
        B_counter += 1
ile_par_C =C_counter // 2
ile_par_B = B_counter // 2
print(ile_par_C + ile_par_B)
