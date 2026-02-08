import heapq

def second_shortest(G, s, d):
    INF = 10**18
    d1 = [INF] * len(G)
    d2 = [INF] * len(G)
    pq = [(0, s)]
    d1[s] = 0
    while pq:
        dcur, u = heapq.heappop(pq)
        for v, w in G[u]:
            nd = dcur + w
            if nd < d1[v]:
                d2[v] = d1[v]
                d1[v] = nd
                heapq.heappush(pq, (d1[v], v))
            elif d1[v] < nd < d2[v]:
                d2[v] = nd
                heapq.heappush(pq, (d2[v], v))
    return d2[d] if d2[d] < INF else -1

N, M, S, D = map(int, input().split())
G = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    G[u].append((v, w))
    G[v].append((u, w))

print(second_shortest(G, S, D))
