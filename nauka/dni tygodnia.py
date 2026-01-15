# Napisz program, który utworzy listę z nazwami dni tygodnia, a następnie wyświetli każdy dzień w osobnej linii z jego numerem (zaczynając
# od 1).



weak = ['poniedzialek','wtorek','sroda','czwartek','piątek','sobota','niedziela']

for index, dzien in enumerate(weak):
    print(dzien,index+1)