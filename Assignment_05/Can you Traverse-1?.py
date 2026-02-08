from collections import deque
import sys
input = sys.stdin.readline

class Graph:
    def __init__(self, n):
        self.V = n
        self.adj = [[] for _ in range(n)]

    def addEdge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    def bfs(self, start):
        visited = [False] * self.V
        queue = deque([start])
        visited[start] = True
        order = [start]

        while queue:
            node = queue.popleft()
            for nei in self.adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    queue.append(nei)
                    order.append(nei)
        return order

n, m = map(int, input().split())
g = Graph(n)

for _ in range(m):
    u, v = map(int, input().split())
    g.addEdge(u - 1, v - 1)

result = g.bfs(0)     # BFS starting from node 0
print(*(x + 1 for x in result))
