MAX = 10**9
def bellman_ford_prosty(edges, n, start):
    dist = [MAX] * (n+1)
    dist[start] = 0
    for a, b, waga in edges:
        if (dist[a] < dist[b] or dist[a] == MAX) and waga < dist[b]:
            if waga < dist[a] and dist[a] != MAX:
                dist[b] = dist[a]
            else:
                dist[b] = waga
    return dist

n, m = map(int, input().split())
edges = []
for i in range(m):
    a, b, waga = map(int, input().split())
    edges.append((a, b, waga))
    edges.append((b, a, waga))

q = int(input())
przejazdy = []
for i in range(q):
    a, b = map(int, input().split())
    przejazdy.append((a, b))

# distances = [MAX] * (n+1)
# for i in range(1, n+1):
#     distances[i]= bellman_ford_prosty(edges, n, i)
distances= bellman_ford_prosty(edges, n, 4)

print("Najkrótsze odległości z wierzchołka 1:")
for i, d in enumerate(distances):
    print(f"Do wierzchołka {i}: {d}")




