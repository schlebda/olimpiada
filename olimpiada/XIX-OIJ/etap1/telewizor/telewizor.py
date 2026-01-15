# W pierwszym wierszu wejścia znajdują się dwie liczby naturalne 𝐻 oraz 𝑊 (1 ≤ 𝐻, 𝑊 ≤ 250), oddzielone pojedynczym
# odstępem. Określają one kolejno maksymalną wysokość oraz maksymalną szerokość ekranu telewizora w centymetrach.
# W drugim wierszu wejścia znajduje się jedna liczba naturalna 𝑁 (1 ≤ 𝑁 ≤ 10) określająca liczbę dostępnych wariantów
# telewizora.
# W trzecim (ostatnim) wierszu wejścia znajduje się ciąg 𝑁 liczb naturalnych 𝐴𝑖 (1 ≤ 𝐴𝑖 ≤ 120) oddzielonych pojedynczymi
# odstępami. Są to długości przekątnych ekranu (w calach) dostępnych modeli telewizora.

# wiersz1 = input().split()
# H = int(wiersz1[0])
# W = int(wiersz1[1])
import math

H, W = map(int, input().split())
N = int(input())
C = list(map(int, input().split()))
odpowiedz = -1
for c in C:
    x = math.sqrt(c*c/(16*16 + 9*9 ))
    szerokosc_telewizora = 16*x*2.54
    wysokosc_telewizora = 9*x*2.54
    if szerokosc_telewizora <= W and wysokosc_telewizora <= H:
        odpowiedz = max(odpowiedz,c)
if odpowiedz == -1:
    print('NIE')
else:
    print(odpowiedz)