import heapq

def dijkstra(G, s):
    dist = [10**18] * len(G)
    pq = [(0, s)]
    dist[s] = 0
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in G[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist

N, M, S, T = map(int, input().split())
G = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    G[u].append((v, w))

DA = dijkstra(G, S)
DB = dijkstra(G, T)

best, meet = 10**18, -1
for u in range(1, N + 1):
    if DA[u] < 10**18 and DB[u] < 10**18:
        cur = max(DA[u], DB[u])
        if cur < best:
            best, meet = cur, u

print(f"{best} {meet}" if meet != -1 else -1)
