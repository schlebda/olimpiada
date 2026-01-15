n = int(input())
times_points =[]
for i in range(n):
    times_points.append(int(input().split()[0]))
times_points.sort()
if times_points[-1] == times_points[-2]:
    print('MINIMUM')
else:
    print('MAKSIMUM')