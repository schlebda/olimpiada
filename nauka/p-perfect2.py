import time

start_time = time.time()
n = 1
while n <= 2000000000:
    p = 1
    sumDiv = 0
    while p<=n/2:
        if n % p == 0:
            sumDiv += p
        p += 1
    if sumDiv == n:
        print('TAK ', n)
    n += 1
    if n % 10000 == 0:
        end_time = time.time()
        duration = end_time - start_time
        start_time = end_time
        print(f"10000 numbers took: {duration:.2f} seconds")
        print('XD')