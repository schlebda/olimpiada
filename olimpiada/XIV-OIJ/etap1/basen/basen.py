N = int(input())
pomiary = list(map(int, input().split()))
czy_rosnie = True
GLUPI_counter_Bajtka = 1
for i in range(len(pomiary) - 1):
    if czy_rosnie and pomiary[i] > pomiary[i + 1]:
        czy_rosnie = False
        GLUPI_counter_Bajtka += 1
    if not czy_rosnie and pomiary[i] < pomiary[i + 1]:
        czy_rosnie = True
        GLUPI_counter_Bajtka += 1
print(GLUPI_counter_Bajtka)
