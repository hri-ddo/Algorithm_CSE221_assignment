from collections import deque
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]

for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

def bfs(start):
    dist = [-1] * (N + 1)
    q = deque([start])
    dist[start] = 0

    far = start

    while q:
        u = q.popleft()
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
                if dist[v] > dist[far]:
                    far = v

    return far, dist[far]

# First BFS
A, _ = bfs(1)

# Second BFS
B, diameter = bfs(A)

print(diameter)
print(A, B)
