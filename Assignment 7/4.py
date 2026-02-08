import heapq

def dijkstra(G, W, s, d):
    dist = [10**18] * len(G)
    pq = [(W[s], s)]
    dist[s] = W[s]
    while pq:
        dcur, u = heapq.heappop(pq)
        if u == d:
            return dcur
        if dcur != dist[u]:
            continue
        for v in G[u]:
            nd = dcur + W[v]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return -1

N, M, S, D = map(int, input().split())
W = [0] + list(map(int, input().split()))
G = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    G[u].append(v)

print(dijkstra(G, W, S, D))