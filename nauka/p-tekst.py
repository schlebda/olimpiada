s = input()
t = ''
i = len(s)-1
while i>=0:
    t = t + s[i]
    i -= 1
if s == t:
    print('TAK')
else:
    print('NIE')
