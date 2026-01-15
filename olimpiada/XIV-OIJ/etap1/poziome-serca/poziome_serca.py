N = int(input())
serce = [' @@@   @@@ ', #0
         '@   @ @   @',#1
         '@    @    @',#2
         '@         @',#3
         ' @       @ ',#4
         '  @     @  ',#5
         '   @   @   ',#6
         '    @ @    ',#7
         '     @     ']#8
for wiersz in serce:
    print((wiersz+' ') * (N - 1), end='')
    print(wiersz)

