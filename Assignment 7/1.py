import heapq
import sys

# Increase recursion depth for deep graphs if necessary, 
# though we are using an iterative approach here.
input = sys.stdin.read

def solve():
    # Read all input at once and use a generator for efficiency
    data = input().split()
    if not data:
        return
    
    it = iter(data)
    
    # Read N, M, S, D
    try:
        N = int(next(it))
        M = int(next(it))
        S = int(next(it))
        D = int(next(it))
    except StopIteration:
        return

    # Read the three lines of M integers
    u_list = [int(next(it)) for _ in range(M)]
    v_list = [int(next(it)) for _ in range(M)]
    w_list = [int(next(it)) for _ in range(M)]

    # Build adjacency list
    adj = [[] for _ in range(N + 1)]
    for i in range(M):
        adj[u_list[i]].append((v_list[i], w_list[i]))

    # Dijkstra's Algorithm
    dist = [float('inf')] * (N + 1)
    parent = [-1] * (N + 1)
    dist[S] = 0
    pq = [(0, S)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue
        
        if u == D:
            break

        for v, weight in adj[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    # Output Result
    if dist[D] == float('inf'):
        print("-1")
    else:
        print(dist[D])
        # Reconstruct path
        path = []
        curr = D
        while curr != -1:
            path.append(curr)
            curr = parent[curr]
        
        # Reverse and print the path
        print(*(path[::-1]))

if __name__ == "__main__":
    solve()