import heapq

def dijkstra(G, s):
    dist = [10**18] * len(G)
    pq = [(0, s)]
    dist[s] = 0
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in G[u]:
            cost = max(d, w)
            if cost < dist[v]:
                dist[v] = cost
                heapq.heappush(pq, (cost, v))
    return dist

N, M = map(int, input().split())
G = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    G[u].append((v, w))
    G[v].append((u, w))

res = dijkstra(G, 1)
print(*[res[i] if res[i] < 10**18 else -1 for i in range(1, N + 1)])