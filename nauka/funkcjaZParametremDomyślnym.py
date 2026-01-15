#
# Napisz funkcję przywitaj_goscia(imie, pora_dnia="dzień"), która wita gościa odpowiednio do pory dnia:
#
# "dzień" → "Dzień dobry [imie]!"
# "rano" → "Dzień dobry [imie]! Jak się spało?"
# # "wieczór" → "Dobry wieczór [imie]!"

def przywitajGoscia(imie, poraDnia,):
    if poraDnia == 'dzien':
        print(f'dzień dobry {imie}!')
    elif poraDnia == 'rano':
        print(f'Dzień dobry {imie}!Jak się spało?')
    elif poraDnia == 'wieczor':
        print(f'Dobry wieczór {imie}1')
przywitajGoscia('żuk', 'rano')
