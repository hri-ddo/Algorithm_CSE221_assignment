import sys
from collections import deque

def solve():
    # Fast I/O
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return

    iterator = iter(data)
    
    try:
        N = int(next(iterator))
        M = int(next(iterator))
        S_count = int(next(iterator))
        Q_count = int(next(iterator))
    except StopIteration:
        return

    # Build Adjacency List
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u = int(next(iterator))
        v = int(next(iterator))
        adj[u].append(v)
        adj[v].append(u)

    # Read Source Nodes
    sources = []
    for _ in range(S_count):
        sources.append(int(next(iterator)))

    # Read Destination Nodes
    # Note: We just need to output the answer for these in order later.
    destinations = []
    for _ in range(Q_count):
        destinations.append(int(next(iterator)))

    # --- Multi-Source BFS ---
    
    # Distance array initialized to -1 (representing infinity/unreachable)
    dist = [-1] * (N + 1)
    queue = deque()

    # Initialize BFS with all source nodes
    for s in sources:
        # If a node is listed as a source multiple times, it doesn't hurt,
        # but the check `dist[s] == -1` ensures we only add it once if needed.
        # However, input guarantees range 1 to N, and usually sets are unique
        # but duplicates in input don't break this logic if we check visited.
        if dist[s] == -1:
            dist[s] = 0
            queue.append(s)

    # Standard BFS Loop
    while queue:
        u = queue.popleft()
        
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)

    # Collect answers for the queries
    results = []
    for d in destinations:
        results.append(str(dist[d]))

    print(" ".join(results))

if __name__ == "__main__":
    solve()