zdanie = input()
print(len(zdanie))
print(zdanie[-1], zdanie[0])
print(zdanie[::-1])

if zdanie[::-1] == zdanie:
    print('TAK')
else:
    print('NIE')


zdanie2 = input()
if sorted(zdanie) == sorted(zdanie2):
    print('ANAGRAM')
else:
    print('NIE ANAGRAM')

