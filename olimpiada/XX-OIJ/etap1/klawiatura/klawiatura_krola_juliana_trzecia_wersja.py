import heapq

S = input().strip()
stos = []
heap = []
usuniete = set()

for znak in S:
    if znak == 'd':
        while heap:
            znak, idx = heapq.heappop(heap)
            if idx not in usuniete:
                usuniete.add(idx)
                break
    else:
        idx = len(stos)
        stos.append(znak)
        heapq.heappush(heap, (-ord(znak), idx))

for i in range(len(stos)):
    if i not in usuniete:
        print(stos[i], end='')

# print(''.join(stos[i] for i in range(len(stos)) if i not in usuniete))
# aaaaabbaaaaabbaaabbbababbccaabcacaaabaaaa
# aaaaabbacaaaacbbacaabbbababbaabacaaabaaaa
# ddbacaadadccdbbdddbcbddcdddacabdbaccdaaaacbbaccaabcbbdcabadbbdccdadabcdacaaabaaaa